from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from crew import (
    run_requirement,
    run_design,
    run_coding,
    run_testing,
    run_deployment,
    run_maintenance,
)
import re
import os
import subprocess
import zipfile
import json
from io import BytesIO
from pathlib import Path

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StartRequest(BaseModel):
    project: str
    description: str = ""

class FeedbackRequest(BaseModel):
    action: str
    changes: str = ""

if not os.path.exists('output'):
    os.makedirs('output')

OUTPUT_ROOT = Path("output")
MERN_ROOT = OUTPUT_ROOT / "mern_project"

def _safe_write_file(base_dir: Path, rel_path: str, content: str) -> None:
    rel_path = rel_path.strip().lstrip("/").replace("\\", "/")
    if not rel_path or rel_path.startswith("..") or "/../" in rel_path:
        raise ValueError(f"Unsafe path: {rel_path}")
    target = base_dir / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")

def save_generated_files(llm_output: str, phase: str) -> bool:
    """
    Persist LLM output to disk.
    - Coding phase: expects ```file:...``` blocks that become a MERN project under output/mern_project.
    - Testing phase: stores test artifacts under output/testing_artifacts.
    - Maintenance phase: stores docs/scripts under output/maintenance_artifacts.
    Backward compatible: if no file blocks exist, stores raw output as output/<phase>.md
    """
    file_blocks = re.findall(r"```file:(.*?)\n([\s\S]*?)```", llm_output)
    if phase == "coding" and file_blocks:
        if MERN_ROOT.exists():
            # clear old generated project
            for p in sorted(MERN_ROOT.rglob("*"), reverse=True):
                if p.is_file():
                    p.unlink()
                elif p.is_dir():
                    try:
                        p.rmdir()
                    except OSError:
                        pass
        MERN_ROOT.mkdir(parents=True, exist_ok=True)
        for raw_path, content in file_blocks:
            _safe_write_file(MERN_ROOT, raw_path, content.rstrip() + "\n")
        # Also keep a copy of the raw LLM output
        (OUTPUT_ROOT / "coding.raw.md").write_text(llm_output, encoding="utf-8")
        return True

    if phase == "testing" and file_blocks:
        test_root = OUTPUT_ROOT / "testing_artifacts"
        test_root.mkdir(parents=True, exist_ok=True)
        for raw_path, content in file_blocks:
            _safe_write_file(test_root, raw_path, content.rstrip() + "\n")
        (OUTPUT_ROOT / "testing.raw.md").write_text(llm_output, encoding="utf-8")
        return True

    if phase == "maintenance" and file_blocks:
        maint_root = OUTPUT_ROOT / "maintenance_artifacts"
        maint_root.mkdir(parents=True, exist_ok=True)
        for raw_path, content in file_blocks:
            _safe_write_file(maint_root, raw_path, content.rstrip() + "\n")
        (OUTPUT_ROOT / "maintenance.raw.md").write_text(llm_output, encoding="utf-8")
        return True

    (OUTPUT_ROOT / f"{phase}.md").write_text(llm_output, encoding="utf-8")
    return False

current_project = None
current_phase = None
results = {}

@app.get("/")
def home():
    return {"message": "Agentic AI SDLC Automation"}

@app.get("/phase/{phase_name}")
def get_phase(phase_name: str):
    if phase_name in results:
        return {"output": results[phase_name]}
    return {"output": "Phase not available"}


def format_llm_error(e: Exception) -> str:
    message = str(e)
    if "max_tokens" in message or "requires more credits" in message or "402" in message:
        return (
            "LLM request failed due to token/credit limits. "
            "Try smaller prompts, lower LLM_MAX_TOKENS, or add credits. "
            f"Error: {message}"
        )
    return message


@app.post("/start")
def start(request: StartRequest):
    global current_project, current_phase, results
    current_project = request.project + " " + request.description
    current_phase = "requirement"
    results = {}
    try:
        output = run_requirement(current_project)
    except Exception as e:
        return {"error": "Requirement phase failed. Please retry. " + format_llm_error(e)}
    results["requirement"] = output
    return {"phase": "requirement", "output": output}

@app.post("/feedback")
def feedback(request: FeedbackRequest):
    global current_phase, results
    if request.action == "approve":
        try:
            if current_phase == "requirement":
                current_phase = "design"
                output = run_design(results["requirement"])
                results["design"] = output
                return {"phase": "design", "output": output}
            elif current_phase == "design":
                current_phase = "coding"
                output = run_coding(results["design"],results["requirement"])
                save_generated_files(output, "coding")
                results["coding"] = output
                return {"phase": "coding", "output": output}
            elif current_phase == "coding":
                current_phase = "testing"
                output = run_testing(results["coding"],results["requirement"])
                save_generated_files(output, "testing")
                results["testing"] = output
                return {"phase": "testing", "output": output}
            elif current_phase == "testing":
                current_phase = "deployment"
                output = run_deployment(results["testing"],results["coding"])
                results["deployment"] = output
                return {"phase": "deployment", "output": output}
            elif current_phase == "deployment":
                current_phase = "maintenance"
                output = run_maintenance(
                    results["deployment"],
                    results["testing"],
                    results["requirement"],
                )
                save_generated_files(output, "maintenance")
                results["maintenance"] = output
                return {"phase": "maintenance", "output": output}
            elif current_phase == "maintenance":
                return {"phase": "completed", "output": "SDLC complete through maintenance handover."}
        except Exception as e:
            return {"error": "Phase failed due to LLM/internal error. Try again with retry. " + format_llm_error(e)}
    elif request.action == "modify":
        changes = (request.changes or "").strip()
        if not changes:
            return {"error": "No changes provided"}

        if current_phase == "requirement":
            output = run_requirement(current_project + "\nUser changes:\n" + changes)
            results["requirement"] = output
            return {"phase": "requirement", "output": output}
        if current_phase == "design":
            base = results.get("requirement", "")
            output = run_design(base + "\nUser design changes:\n" + changes)
            results["design"] = output
            return {"phase": "design", "output": output}
        try:
            if current_phase == "coding":
                base = results.get("design", "")
                output = run_coding(base + "\nUser coding changes:\n" + changes)
                save_generated_files(output, "coding")
                results["coding"] = output
                return {"phase": "coding", "output": output}
            if current_phase == "testing":
                base = results.get("coding", "")
                output = run_testing(base + "\nUser testing changes:\n" + changes)
                save_generated_files(output, "testing")
                results["testing"] = output
                return {"phase": "testing", "output": output}
            if current_phase == "deployment":
                base = results.get("testing", "")
                output = run_deployment(base + "\nUser deployment changes:\n" + changes)
                results["deployment"] = output
                return {"phase": "deployment", "output": output}
            if current_phase == "maintenance":
                base = results.get("deployment", "")
                output = run_maintenance(
                    base + "\nUser maintenance changes:\n" + changes,
                    results.get("testing", ""),
                    results.get("requirement", ""),
                )
                save_generated_files(output, "maintenance")
                results["maintenance"] = output
                return {"phase": "maintenance", "output": output}
        except Exception as e:
            return {"error": "Phase failed due to LLM/internal error. Try again with retry. " + format_llm_error(e)}

        return {"error": "Unknown phase for modify"}
    return {"error": "Invalid action"}

@app.post("/run_code")
def run_code():
    try:
        # Best-effort: run the MERN server if present
        server_entry = MERN_ROOT / "server" / "src" / "index.js"
        if not server_entry.exists():
            server_entry = MERN_ROOT / "server.js"
        if server_entry.exists():
            result = subprocess.run(['node', str(server_entry)], capture_output=True, text=True, timeout=10)
            return {"output": result.stdout, "error": result.stderr}
        return {"error": "No runnable server entry found. Generate code in Coding phase first."}
    except Exception as e:
        return {"error": str(e)}

@app.post("/run_mern_tests")
def run_mern_tests():
    """
    Best-effort test runner for the generated MERN project.
    Looks for server/package.json and client/package.json under output/mern_project
    and runs their configured test scripts if present.
    """
    report = {}

    def run_npm_test(package_dir: Path, label: str):
        pkg_file = package_dir / "package.json"
        if not pkg_file.exists():
            report[label] = {"error": "package.json not found"}
            return
        try:
            pkg = json.loads(pkg_file.read_text(encoding="utf-8"))
        except Exception as e:
            report[label] = {"error": f"Failed to read package.json: {e}"}
            return

        scripts = pkg.get("scripts") or {}
        if "test" not in scripts:
            report[label] = {"error": "No test script defined in package.json"}
            return
        try:
            result = subprocess.run(
                ["npm", "test"],
                cwd=str(package_dir),
                capture_output=True,
                text=True,
                timeout=120
            )
            report[label] = {
                "exit_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
            }
        except Exception as e:
            report[label] = {"error": str(e)}

    server_dir = MERN_ROOT / "server"
    client_dir = MERN_ROOT / "client"

    if MERN_ROOT.exists():
        if server_dir.exists():
            run_npm_test(server_dir, "server")
        if client_dir.exists():
            run_npm_test(client_dir, "client")
    else:
        report["error"] = "No generated MERN project found. Run Coding phase first."

    return report

@app.get("/download")
def download():
    zip_buffer = BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        # Prefer zipping the MERN project if it exists; otherwise zip the whole output folder.
        base_dir = MERN_ROOT if MERN_ROOT.exists() else OUTPUT_ROOT
        for root, dirs, files in os.walk(base_dir):
            for file in files:
                abs_path = os.path.join(root, file)
                rel_path = os.path.relpath(abs_path, base_dir)
                zip_file.write(abs_path, rel_path)
    zip_buffer.seek(0)
    filename = "mern_project.zip" if MERN_ROOT.exists() else "output.zip"
    return Response(zip_buffer.getvalue(), media_type='application/zip', headers={"Content-Disposition": f"attachment; filename={filename}"})