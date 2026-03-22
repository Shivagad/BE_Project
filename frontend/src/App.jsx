import { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, NavLink, useLocation, useNavigate } from 'react-router-dom'
import mermaid from 'mermaid'
import Editor from '@monaco-editor/react'
import './App.css'
import LLMOutputRenderer from './LLMOutputRenderer'

mermaid.initialize({ startOnLoad: true })

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

const phaseColors = {
  requirement: 'linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%)',
  design: 'linear-gradient(135deg, #f3e5f5 0%, #e1bee7 100%)',
  coding: 'linear-gradient(135deg, #e8f5e8 0%, #c8e6c9 100%)',
  testing: 'linear-gradient(135deg, #fff3e0 0%, #ffcc02 100%)',
  deployment: 'linear-gradient(135deg, #fce4ec 0%, #f8bbd9 100%)',
  maintenance: 'linear-gradient(135deg, #e0f2f1 0%, #b2dfdb 100%)',
  completed: 'linear-gradient(135deg, #f1f8e9 0%, #dcedc8 100%)'
}

function Landing() {
  const [project, setProject] = useState('')
  const [description, setDescription] = useState('')
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()
  const startProject = async () => {
    if (!project.trim()) return
    setLoading(true)
    try {
      const response = await fetch(`${API_BASE}/start`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ project, description })
      })
      if (!response.ok) {
        const text = await response.text()
        // eslint-disable-next-line no-alert
        alert(`Failed to start SDLC run: ${response.status} ${text}`)
      } else {
        navigate('/requirement')
      }
    } catch (err) {
      // eslint-disable-next-line no-alert
      alert(`Could not reach backend at ${API_BASE}.\n\n${String(err)}`)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="landing-hero">
      <div>
        <h1>Agentic SDLC Automation</h1>
        <p className="topbar-subtitle">
          Orchestrate requirements, design, MERN code generation, testing, deployment, and post‑release maintenance from a single AI‑driven console.
        </p>
      </div>
      <div className="landing-form">
        <label className="label">
          Project name
          <input
            className="input"
            type="text"
            placeholder="e.g. Smart Fleet Management Platform"
            value={project}
            onChange={(e) => setProject(e.target.value)}
          />
        </label>
        <label className="label">
          Brief description (optional)
          <textarea
            className="textarea"
            placeholder="What problem are you solving? Who are the users? Any constraints?"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />
        </label>
        <div style={{ display: 'flex', gap: 8 }}>
          <button
            className="primary-button"
            onClick={startProject}
            disabled={!project.trim() || loading}
          >
            {loading ? 'Starting…' : 'Start SDLC run'}
          </button>
          <button
            className="secondary-button"
            type="button"
            onClick={() => navigate('/about')}
          >
            Learn how it works
          </button>
        </div>
      </div>
    </div>
  )
}

function PhasePage({ phase }) {
  const [output, setOutput] = useState('')
  const [changes, setChanges] = useState('')
  const [loading, setLoading] = useState(false)
  const [codeOutput, setCodeOutput] = useState('')
  const [testReport, setTestReport] = useState(null)
  const [files, setFiles] = useState([])
  const [selectedFile, setSelectedFile] = useState(null)
  const [fileContent, setFileContent] = useState('')
  const [parsedFiles, setParsedFiles] = useState({})
  const [terminalInput, setTerminalInput] = useState('')
  const [terminalOutput, setTerminalOutput] = useState('[Terminal ready - commands run in output/mern_project directory]')
  const navigate = useNavigate()
  const [saveStatus, setSaveStatus] = useState('')
  const handleSaveFile = async () => {
    if (!selectedFile) return
    setSaveStatus('Saving...')
    try {
      const res = await fetch(`${API_BASE}/save_file`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ path: selectedFile, content: parsedFiles[selectedFile] })
      })
      const data = await res.json()
      if (data.success) setSaveStatus('Saved!')
      else setSaveStatus('Error: ' + (data.error || 'Unknown'))
    } catch (e) {
      setSaveStatus('Error: ' + e.message)
    }
    setTimeout(() => setSaveStatus(''), 2000)
  }

  const parseFileBlocks = (text) => {
    const fileBlocks = {}
    const regex = /```file:(.*?)\n([\s\S]*?)```/g
    let match
    while ((match = regex.exec(text)) !== null) {
      const path = match[1].trim()
      const content = match[2].rstrip ? match[2].rstrip() : match[2].replace(/\n+$/, '')
      fileBlocks[path] = content + '\n'
    }
    return fileBlocks
  }

  const buildFileTree = (files) => {
    const tree = {}
    files.forEach(file => {
      const parts = file.split('/')
      let current = tree
      parts.forEach((part, index) => {
        if (!current[part]) {
          current[part] = index === parts.length - 1 ? null : {}
        }
        current = current[part]
      })
    })
    return tree
  }

  const renderTree = (tree, path = '') => {
    return Object.keys(tree).map(key => {
      const fullPath = path ? `${path}/${key}` : key
      if (tree[key] === null) {
        return (
          <li key={fullPath} onClick={() => setSelectedFile(fullPath)} style={{ cursor: 'pointer', color: selectedFile === fullPath ? '#1976d2' : undefined }}>
            📄 {key}
          </li>
        )
      } else {
        return (
          <li key={fullPath}>
            📁 {key}
            <ul>{renderTree(tree[key], fullPath)}</ul>
          </li>
        )
      }
    })
  }

  useEffect(() => {
    const fetchPhase = async () => {
      setLoading(true)
      try {
        const response = await fetch(`${API_BASE}/phase/${phase}`)
        const data = await response.json()
        const phaseOutput = String(data.output || '')
        setOutput(phaseOutput)
        if (phase === 'coding') {
          const filesObj = parseFileBlocks(phaseOutput)
          setParsedFiles(filesObj)
          setFiles(Object.keys(filesObj))
        }
      } catch (err) {
        setOutput(`Error contacting backend at ${API_BASE}/phase/${phase}:\n${String(err)}`)
      } finally {
        setLoading(false)
      }
    }
    fetchPhase()
  }, [phase])

  // Auto-select the first file when files change (for Coding phase)
  useEffect(() => {
    if (phase === 'coding' && files.length > 0 && !selectedFile) {
      setSelectedFile(files[0])
    }
  }, [files, phase, selectedFile])

  useEffect(() => {
    if (phase === 'coding' && selectedFile) {
      setFileContent(parsedFiles[selectedFile] || 'File not found')
    }
  }, [selectedFile, parsedFiles, phase])

  useEffect(() => {
    if (!output) return
    try {
      mermaid.run({ querySelector: '.mermaid' })
    } catch {
      // ignore render errors
    }
  }, [output])

  const submitFeedback = async (action) => {
    setLoading(true)
    try {
      const response = await fetch(`${API_BASE}/feedback`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action, changes })
      })
      const data = await response.json()
      if (data.error) {
        // eslint-disable-next-line no-alert
        alert(data.error)
      } else {
        if (data.phase === 'completed') {
          navigate('/completed')
        } else {
          navigate(`/${data.phase}`)
        }
      }
      setChanges('')
    } catch (err) {
      // eslint-disable-next-line no-alert
      alert(`Error sending feedback to ${API_BASE}:\n${String(err)}`)
    } finally {
      setLoading(false)
    }
  }

  const runCode = async () => {
    const response = await fetch(`${API_BASE}/run_code`, { method: 'POST' })
    const data = await response.json()
    setCodeOutput(data.output || data.error)
  }

  const downloadCode = () => {
    window.open(`${API_BASE}/download`, '_blank')
  }

  const selectFile = (filePath) => {
    setSelectedFile(filePath)
    setFileContent(parsedFiles[filePath] || 'File not found')
  }

  const runMernTests = async () => {
    setLoading(true)
    const response = await fetch(`${API_BASE}/run_mern_tests`, { method: 'POST' })
    const data = await response.json()
    setTestReport(data)
    setLoading(false)
  }

  const sanitizeHtml = (html) => {
    return html.replace(/<script[\s\S]*?>[\s\S]*?<\/script>/gi, '')
  }

  const renderOutput = (text, phase) => {
    if (!text) {
      return <p className="card-body">No output yet. Run the previous phase to generate artifacts.</p>
    }

    if (phase === 'requirement' && /<\/?(div|h[1-6]|p|ul|ol|li|span|strong|em|b|i|section|article|style|br|hr|table|tr|td|th|tbody|thead|blockquote|pre|code)[^>]*>/i.test(text)) {
      return (
        <div
          className="requirement-output"
          dangerouslySetInnerHTML={{ __html: sanitizeHtml(text) }}
        />
      )
    }

    const parts = text.split(/(```mermaid[\s\S]*?```)/g)
    return parts.map((part, index) => {
      if (part.startsWith('```mermaid')) {
        const diagram = part.replace(/```mermaid\n?/, '').replace(/```\n?$/, '')
        return <div key={index} className="mermaid">{diagram}</div>
      } else {
        const lines = part.split('\n').filter((line) => line.trim())
        return (
          <ul key={index} className="output-list">
            {lines.map((line, i) => (
              <li key={i}>{line}</li>
            ))}
          </ul>
        )
      }
    })
  }

  const prettyPhase =
    phase.charAt(0).toUpperCase() + phase.slice(1)

  // Handle code editing
  const handleEditorChange = (value) => {
    if (selectedFile) {
      setParsedFiles((prev) => ({ ...prev, [selectedFile]: value }))
    }
  }

  // New file creation
  const handleNewFile = () => {
    const filename = prompt('Enter new file path (e.g. src/newfile.js):')
    if (filename && !parsedFiles[filename]) {
      setParsedFiles((prev) => ({ ...prev, [filename]: '' }))
      setFiles((prev) => [...prev, filename])
      setSelectedFile(filename)
    }
  }

  // Simulated terminal (now real via backend)
  const handleTerminalRun = async () => {
    if (!terminalInput.trim()) return
    setTerminalOutput((prev) => prev + `\n$ ${terminalInput}`)
    try {
      const res = await fetch(`${API_BASE}/execute_command`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ command: terminalInput })
      })
      const data = await res.json()
      let output = ''
      if (data.stdout) output += `\n${data.stdout}`
      if (data.stderr) output += `\n${data.stderr}`
      if (data.error) output += `\nError: ${data.error}`
      setTerminalOutput((prev) => prev + output)
    } catch (e) {
      setTerminalOutput((prev) => prev + `\nError: ${e.message}`)
    }
    setTerminalInput('')
  }

  return (
    <>
      {loading && (
        <div className="loader-overlay">
          <div className="loader" />
        </div>
      )}
      <div
        className="phase-layout"
        style={{ background: phaseColors[phase] || phaseColors.requirement, minHeight: '100vh', height: '100vh' }}
      >
        <div className="phase-main">
          <div className="phase-main-header">
            <div className="phase-main-title"> Agent Generated {prettyPhase} output</div>
          </div>
          <div className="phase-main-body">
            {phase === 'coding' ? (
              <div className="ide-page" style={{ minHeight: '70vh', height: '70vh', marginBottom: 24, display: 'flex', flexDirection: 'row', width: '100%' }}>
                <div className="ide-filetree">
                  <div style={{ display: 'flex', alignItems: 'center', marginBottom: 8 }}>
                    <h4 style={{ flex: 1 }}>File Structure</h4>
                    <button className="primary-button" style={{ fontSize: 12, padding: '4px 8px' }} onClick={handleNewFile}>+ New File</button>
                  </div>
                  <ul className="file-tree">
                    {renderTree(buildFileTree(files))}
                  </ul>
                </div>
                <div className="ide-editor" style={{ flex: 2, display: 'flex', flexDirection: 'column', height: '100%' }}>
                  <Editor
                    height="40vh"
                    defaultLanguage="javascript"
                    value={selectedFile ? parsedFiles[selectedFile] : ''}
                    onChange={handleEditorChange}
                    options={{ readOnly: false, fontSize: 16 }}
                  />
                  <div className="ide-terminal" style={{ background: '#181c24', color: '#fff', padding: 8, marginTop: 8, borderRadius: 4, flex: 1, display: 'flex', flexDirection: 'column', minHeight: 0 }}>
                    <div style={{ flex: 1, overflowY: 'auto', fontFamily: 'monospace', fontSize: 15, marginBottom: 4, whiteSpace: 'pre-wrap' }}>{terminalOutput || '[Terminal ready]'}</div>
                    <div style={{ display: 'flex', gap: 4 }}>
                      <input
                        style={{ flex: 1, fontFamily: 'monospace', fontSize: 15, borderRadius: 4, border: '1px solid #333', background: '#222', color: '#fff', padding: '4px 8px' }}
                        value={terminalInput}
                        onChange={e => setTerminalInput(e.target.value)}
                        onKeyDown={e => { if (e.key === 'Enter') handleTerminalRun() }}
                        placeholder="Type a command..."
                      />
                      <button className="primary-button" style={{ fontSize: 13, padding: '4px 10px' }} onClick={handleTerminalRun}>Run</button>
                    </div>
                  </div>
                </div>
              </div>
            ) : (
              <LLMOutputRenderer text={output} phase={phase} />
            )}
          </div>
        </div>
        <div className="phase-side">
          <div className="card">
            <div className="card-title">Review & iterate</div>
            <div className="card-body" style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
              <textarea
                className="textarea"
                placeholder="Optional change request for this phase…"
                value={changes}
                onChange={(e) => setChanges(e.target.value)}
              />
              <div style={{ display: 'flex', gap: 8 }}>
                <button
                  className="primary-button"
                  onClick={() => submitFeedback('approve')}
                  disabled={loading}
                >
                  Approve & move next
                </button>
                <button
                  className="secondary-button"
                  onClick={() => submitFeedback('modify')}
                  disabled={loading || !changes.trim()}
                >
                  Refine with changes
                </button>
              </div>
            </div>
          </div>
          {phase === 'coding' && (
            <div className="card">
              <div className="card-title">MERN code bundle</div>
              <div className="card-body" style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
                <button className="primary-button" type="button" onClick={downloadCode}>
                  Download MERN zip
                </button>
                <ul className="info-list">
                  <li>Unzip <code>mern_project.zip</code>.</li>
                  <li>In <code>server/</code>: run <code>npm install</code> then <code>npm start</code>.</li>
                  <li>In <code>client/</code>: run <code>npm install</code> then <code>npm run dev</code>.</li>
                </ul>
              </div>
            </div>
          )}
          {phase === 'testing' && (
            <div className="card">
              <div className="card-title">Execute generated tests</div>
              <div className="card-body" style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
                <button className="primary-button" type="button" onClick={runMernTests}>
                  Run MERN test suites
                </button>
                {testReport && (
                  <div className="code-output">
                    {JSON.stringify(testReport, null, 2)}
                  </div>
                )}
              </div>
            </div>
          )}
          {phase === 'deployment' && (
            <div className="card">
              <div className="card-title">Deployment checklist</div>
              <div className="card-body">
                <ul className="metrics-list">
                  <li>1. Provision environment (e.g. Render, Railway, or AWS EC2).</li>
                  <li>2. Configure MongoDB (Atlas or managed cluster) and set <code>MONGO_URI</code>.</li>
                  <li>3. Build client with <code>npm run build</code> in <code>client/</code>.</li>
                  <li>4. Deploy Node API (Docker or Node PM2) and expose HTTPS endpoint.</li>
                  <li>5. Point frontend environment to the live API base URL.</li>
                  <li>6. Enable basic monitoring (logs, uptime checks) and error alerts.</li>
                </ul>
              </div>
            </div>
          )}
          {phase === 'maintenance' && (
            <div className="card">
              <div className="card-title">Maintenance agent focus</div>
              <div className="card-body">
                <ul className="metrics-list">
                  <li>SRE handover: SLIs/SLOs, on-call, and error budgets aligned to your SRS.</li>
                  <li>Runbooks for routine ops, incidents, patching, and change management.</li>
                  <li>Optional scripts saved under <code>output/maintenance_artifacts/</code> when the model emits <code>file:</code> blocks.</li>
                </ul>
              </div>
            </div>
          )}
        </div>
      </div>
    </>
  )
}

function Completed() {
  return (
    <div>
      <h2>Project completed</h2>
      <p className="topbar-subtitle">
        All SDLC phases through maintenance are finished. Operate the MERN application using the generated runbooks or iterate on any phase.
      </p>
      <ul className="info-list">
        <li>Generated artifacts are available under the <code>output/</code> folder.</li>
        <li>The MERN project lives at <code>output/mern_project/</code>; tests and maintenance docs may appear under <code>testing_artifacts/</code> and <code>maintenance_artifacts/</code>.</li>
      </ul>
    </div>
  )
}

function About() {
  return (
    <div>
      <h2>How this SDLC agent works</h2>
      <p className="topbar-subtitle">
        Each phase is powered by a specialized AI agent coordinating over your project description and previous outputs.
      </p>
      <ul className="info-list">
        <li><strong>Requirements</strong>: Generates a detailed SRS with actors, flows, and constraints.</li>
        <li><strong>Design</strong>: Produces architecture, ER, sequence, and component diagrams using Mermaid.</li>
        <li><strong>Coding</strong>: Emits a full MERN stack codebase as a downloadable zip.</li>
        <li><strong>Testing</strong>: Produces runnable Jest/Vitest assets, CI snippets, and requirement traceability—not generic test advice.</li>
        <li><strong>Deployment</strong>: Produces Docker, CI/CD, monitoring, and command-level runbooks for real releases.</li>
        <li><strong>Maintenance</strong>: Post-deployment SRE handover—SLIs/SLOs, patching, incidents, and ongoing change management.</li>
      </ul>
    </div>
  )
}

function ShellLayout({ children }) {
  const location = useLocation()
  const currentPhaseRoute = location.pathname.split('/')[1] || ''

  const phaseOrder = ['requirement', 'design', 'coding', 'testing', 'deployment', 'maintenance']

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div>
          <div className="sidebar-title">SDLC Console</div>
          <div className="sidebar-subtitle">Automation of SDLC phases with agentic AI</div>
        </div>
        <div>
          <div className="nav-section-label">Overview</div>
          <ul className="nav-list">
            <li>
              <NavLink
                to="/"
                className={({ isActive }) =>
                  `nav-link ${isActive ? 'nav-link-active' : ''}`
                }
              >
                <span>New project run</span>
              </NavLink>
            </li>
            <li>
              <NavLink
                to="/about"
                className={({ isActive }) =>
                  `nav-link ${isActive ? 'nav-link-active' : ''}`
                }
              >
                <span>How it works</span>
              </NavLink>
            </li>
          </ul>
        </div>
        <div>
          <div className="nav-section-label">SDLC phases</div>
          <ul className="nav-list">
            {phaseOrder.map((p) => (
              <li key={p}>
                <NavLink
                  to={`/${p}`}
                  className={({ isActive }) =>
                    `nav-link ${isActive ? 'nav-link-active' : ''}`
                  }
                >
                  <span>
                    {p === 'maintenance' ? 'Maintenance' : p.charAt(0).toUpperCase() + p.slice(1)}
                  </span>
                  <span className="phase-chip">
                    {p === currentPhaseRoute ? 'Active' : 'Ready'}
                  </span>
                </NavLink>
              </li>
            ))}
          </ul>
        </div>
      </aside>
      <main className="main-content">
        <div className="topbar">
          <div>
            <div className="topbar-title">Automation of SDLC phases using agentic AI</div>
            <div className="topbar-subtitle">
              Move from idea to deployable MERN implementation with AI‑assisted requirements, design, coding, testing, deployment, and maintenance.
            </div>
          </div>
          {currentPhaseRoute && phaseOrder.includes(currentPhaseRoute) && (
            <div className="badge-phase">
              <span className="badge-dot" />
              <span>
                {currentPhaseRoute.charAt(0).toUpperCase() + currentPhaseRoute.slice(1)} phase
              </span>
            </div>
          )}
        </div>
        {children}
      </main>
    </div>
  )
}

function IDEPage({ files, parsedFiles }) {
  const [selectedFile, setSelectedFile] = useState(Object.keys(parsedFiles)[0] || '')
  const [fileContent, setFileContent] = useState(parsedFiles[selectedFile] || '')

  useEffect(() => {
    setFileContent(parsedFiles[selectedFile] || '')
  }, [selectedFile, parsedFiles])

  const buildFileTree = (files) => {
    const tree = {}
    files.forEach(file => {
      const parts = file.split('/')
      let current = tree
      parts.forEach((part, index) => {
        if (!current[part]) {
          current[part] = index === parts.length - 1 ? null : {}
        }
        current = current[part]
      })
    })
    return tree
  }

  const renderTree = (tree, path = '') => {
    return Object.keys(tree).map(key => {
      const fullPath = path ? `${path}/${key}` : key
      if (tree[key] === null) {
        return (
          <li key={fullPath} onClick={() => setSelectedFile(fullPath)} style={{ cursor: 'pointer', color: selectedFile === fullPath ? '#1976d2' : undefined }}>
            📄 {key}
          </li>
        )
      } else {
        return (
          <li key={fullPath}>
            📁 {key}
            <ul>{renderTree(tree[key], fullPath)}</ul>
          </li>
        )
      }
    })
  }

  return (
    <div className="ide-page">
      <div className="ide-filetree">
        <h4>File Structure</h4>
        <ul className="file-tree">
          {renderTree(buildFileTree(files))}
        </ul>
      </div>
      <div className="ide-editor">
        <Editor
          height="90vh"
          defaultLanguage="javascript"
          value={fileContent}
          options={{ readOnly: true, fontSize: 16 }}
        />
      </div>
    </div>
  )
}

function App() {
  const [parsedFiles, setParsedFiles] = useState({})
  const [files, setFiles] = useState([])
  return (
    <Router>
      <ShellLayout>
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/about" element={<About />} />
          <Route path="/requirement" element={<PhasePage phase="requirement" />} />
          <Route path="/design" element={<PhasePage phase="design" />} />
          <Route path="/coding" element={<PhasePage phase="coding" setParsedFiles={setParsedFiles} setFiles={setFiles} />} />
          <Route path="/testing" element={<PhasePage phase="testing" />} />
          <Route path="/deployment" element={<PhasePage phase="deployment" />} />
          <Route path="/maintenance" element={<PhasePage phase="maintenance" />} />
          <Route path="/ide" element={<IDEPage files={files} parsedFiles={parsedFiles} />} />
          <Route path="/completed" element={<Completed />} />
        </Routes>
      </ShellLayout>
    </Router>
  )
}

export default App
