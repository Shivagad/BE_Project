// LLMOutputRenderer.jsx
// Drop-in replacement for the renderOutput function in your PhasePage component.
// Usage: <LLMOutputRenderer text={output} phase={phase} />

import { useEffect, useRef } from "react";
import mermaid from "mermaid";

/* ─── Palette & font tokens (edit to match your brand) ─── */
const TOKEN = {
  fontDisplay: "'Sora', 'Segoe UI', sans-serif",
  fontMono: "'JetBrains Mono', 'Fira Code', 'Courier New', monospace",
  fontBody: "'Inter', 'Segoe UI', sans-serif",



  body: "#1e293b",
  muted: "#64748b",
  code: "#be185d",
  codeBg: "#fdf2f8",
  blockquoteBorder: "#3b82f6",
  blockquoteBg: "#eff6ff",
  tableBorder: "#e2e8f0",
  tableHeaderBg: "#f8fafc",
  tableStripeBg: "#f1f5f9",
  tagBg: "#dbeafe",
  tagText: "#1e40af",
  hrColor: "#e2e8f0",
  linkColor: "#2563eb",
  h1: "#f1f5f9",
  h2: "#7dd3fc",
  h3: "#38bdf8",
  h4: "#60a5fa",
  h5: "#93c5fd",
  body: "#e2e8f0",
  muted: "#94a3b8",
};

/* ─── Inline markdown parser ─── */
function parseInline(text) {
  // Order matters: bold > italic > code > link
  return text
    .replace(/\*\*\*(.+?)\*\*\*/g, "<strong><em>$1</em></strong>")
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
    .replace(/__(.+?)__/g, "<strong>$1</strong>")
    .replace(/\*(.+?)\*/g, "<em>$1</em>")
    .replace(/_(.+?)_/g, "<em>$1</em>")
    .replace(/`([^`]+)`/g, `<code style="font-family:${TOKEN.fontMono};font-size:0.85em;background:${TOKEN.codeBg};color:${TOKEN.code};padding:2px 6px;border-radius:4px;border:1px solid #fce7f3;">$1</code>`)
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, `<a href="$2" target="_blank" rel="noopener" style="color:${TOKEN.linkColor};text-decoration:underline;text-underline-offset:2px;">$1</a>`);
}

/* ─── Table renderer ─── */
function renderTable(lines) {
  const rows = lines.map((l) =>
    l
      .replace(/^\|/, "")
      .replace(/\|$/, "")
      .split("|")
      .map((c) => c.trim())
  );
  const [head, , ...body] = rows;
  return (
    <div style={{ overflowX: "auto", margin: "18px 0" }}>
      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
          fontSize: "0.875rem",
          fontFamily: TOKEN.fontBody,
          border: `1px solid ${TOKEN.tableBorder}`,
          borderRadius: 8,
          overflow: "hidden",
        }}
      >
        <thead>
          <tr style={{ background: TOKEN.tableHeaderBg }}>
            {head.map((h, i) => (
              <th
                key={i}
                style={{
                  padding: "10px 14px",
                  textAlign: "left",
                  fontWeight: 700,
                  color: TOKEN.h2,
                  borderBottom: `2px solid ${TOKEN.tableBorder}`,
                  letterSpacing: "0.03em",
                  fontSize: "0.8rem",
                  textTransform: "uppercase",
                }}
                dangerouslySetInnerHTML={{ __html: parseInline(h) }}
              />
            ))}
          </tr>
        </thead>
        <tbody>
          {body.map((row, ri) => (
            <tr
              key={ri}
              style={{ background: ri % 2 === 1 ? TOKEN.tableStripeBg : "transparent" }}
            >
              {row.map((cell, ci) => (
                <td
                  key={ci}
                  style={{
                    padding: "9px 14px",
                    color: TOKEN.body,
                    borderBottom: `1px solid ${TOKEN.tableBorder}`,
                    lineHeight: 1.55,
                  }}
                  dangerouslySetInnerHTML={{ __html: parseInline(cell) }}
                />
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

/* ─── Code block renderer ─── */
function CodeBlock({ lang, code }) {
  return (
    <div style={{ margin: "16px 0", borderRadius: 10, overflow: "hidden", boxShadow: "0 2px 12px rgba(0,0,0,0.10)" }}>
      {lang && (
        <div
          style={{
            background: "#0f172a",
            color: "#94a3b8",
            fontFamily: TOKEN.fontMono,
            fontSize: "0.72rem",
            padding: "6px 14px",
            letterSpacing: "0.08em",
            textTransform: "uppercase",
            borderBottom: "1px solid #1e293b",
          }}
        >
          {lang}
        </div>
      )}
      <pre
        style={{
          background: "#0f172a",
          color: "#e2e8f0",
          fontFamily: TOKEN.fontMono,
          fontSize: "0.82rem",
          padding: "16px 18px",
          margin: 0,
          overflowX: "auto",
          lineHeight: 1.65,
          whiteSpace: "pre-wrap",
          wordBreak: "break-all",
        }}
      >
        <code>{code}</code>
      </pre>
    </div>
  );
}

/* ─── Mermaid diagram renderer ─── */
let mermaidId = 0;
function MermaidBlock({ code }) {
  const ref = useRef(null);
  const id = useRef(`mermaid-${++mermaidId}`);
  useEffect(() => {
    if (!ref.current) return;
    ref.current.innerHTML = code;
    ref.current.removeAttribute("data-processed");
    try { mermaid.run({ nodes: [ref.current] }); } catch {}
  }, [code]);
  return (
    <div
      style={{
        background: "#fff",
        borderRadius: 10,
        padding: "18px 14px",
        margin: "18px 0",
        boxShadow: "0 1px 8px rgba(0,0,0,0.07)",
        overflowX: "auto",
        border: "1px solid #e2e8f0",
      }}
    >
      <div className="mermaid" ref={ref} id={id.current}>{code}</div>
    </div>
  );
}

/* ─── List renderer ─── */
function ListBlock({ items, ordered, depth = 0 }) {
  const Tag = ordered ? "ol" : "ul";
  return (
    <Tag
      style={{
        margin: depth === 0 ? "10px 0 10px 0" : "4px 0",
        paddingLeft: 22,
        lineHeight: 1.7,
        listStyleType: ordered ? "decimal" : depth === 0 ? "disc" : depth === 1 ? "circle" : "square",
      }}
    >
      {items.map((item, i) => {
        if (item.type === "item") {
          return (
            <li
              key={i}
              style={{
                color: TOKEN.body,
                fontSize: "0.9rem",
                fontFamily: TOKEN.fontBody,
                marginBottom: 4,
              }}
              dangerouslySetInnerHTML={{ __html: parseInline(item.text) }}
            />
          );
        }
        if (item.type === "sublist") {
          return <ListBlock key={i} items={item.items} ordered={item.ordered} depth={depth + 1} />;
        }
        return null;
      })}
    </Tag>
  );
}

/* ─── Badge / tag line detector ─── */
// Lines like "FR-001 | Module | ..." render as tag rows
function isBadgeLine(line) {
  return /^(FR|NFR|UC|BR|AC|ADR|AR)-\d+\s*\|/.test(line.trim());
}

function BadgeLine({ line }) {
  const parts = line.split("|").map((p) => p.trim());
  const [id, ...rest] = parts;
  return (
    <div
      style={{
        display: "flex",
        flexWrap: "wrap",
        gap: 8,
        alignItems: "baseline",
        padding: "8px 12px",
        background: "#f8fafc",
        borderRadius: 8,
        borderLeft: `3px solid ${TOKEN.h3}`,
        margin: "5px 0",
        fontFamily: TOKEN.fontBody,
        fontSize: "0.86rem",
      }}
    >
      <span
        style={{
          background: TOKEN.tagBg,
          color: TOKEN.tagText,
          fontFamily: TOKEN.fontMono,
          fontWeight: 700,
          fontSize: "0.78rem",
          padding: "2px 8px",
          borderRadius: 5,
          letterSpacing: "0.05em",
          flexShrink: 0,
        }}
      >
        {id}
      </span>
      {rest.map((r, i) => (
        <span
          key={i}
          style={{
            color: i === rest.length - 1 ? TOKEN.muted : TOKEN.body,
            fontStyle: i === rest.length - 1 ? "italic" : "normal",
            fontSize: i === rest.length - 1 ? "0.83rem" : "0.88rem",
          }}
          dangerouslySetInnerHTML={{ __html: parseInline(r) }}
        />
      ))}
    </div>
  );
}

/* ─── Horizontal rule ─── */
function HR() {
  return (
    <hr
      style={{
        border: "none",
        borderTop: `2px solid ${TOKEN.hrColor}`,
        margin: "24px 0",
      }}
    />
  );
}

/* ─── Main parse & render function ─── */
function parseBlocks(text) {
  const lines = text.split("\n");
  const blocks = [];
  let i = 0;

  while (i < lines.length) {
    const raw = lines[i];
    const line = raw.trimEnd();

    // ── Blank line
    if (!line.trim()) { i++; continue; }

    // ── Mermaid
    if (line.trim().startsWith("```mermaid")) {
      const code = [];
      i++;
      while (i < lines.length && !lines[i].trim().startsWith("```")) {
        code.push(lines[i]);
        i++;
      }
      i++;
      blocks.push({ type: "mermaid", code: code.join("\n") });
      continue;
    }

    // ── Fenced code block
    if (line.trim().startsWith("```")) {
      const lang = line.trim().slice(3).trim();
      const code = [];
      i++;
      while (i < lines.length && !lines[i].trim().startsWith("```")) {
        code.push(lines[i]);
        i++;
      }
      i++;
      blocks.push({ type: "code", lang, code: code.join("\n") });
      continue;
    }

    // ── HR
    if (/^[-*_]{3,}$/.test(line.trim()) || /^={3,}$/.test(line.trim())) {
      blocks.push({ type: "hr" });
      i++;
      continue;
    }

    // ── Headings
    const hm = line.match(/^(#{1,6})\s+(.+)/);
    if (hm) {
      blocks.push({ type: "heading", level: hm[1].length, text: hm[2].trim() });
      i++;
      continue;
    }

    // ── Blockquote
    if (line.trim().startsWith(">")) {
      const bq = [];
      while (i < lines.length && lines[i].trim().startsWith(">")) {
        bq.push(lines[i].trim().replace(/^>\s?/, ""));
        i++;
      }
      blocks.push({ type: "blockquote", lines: bq });
      continue;
    }

    // ── Table (line contains |)
    if (line.includes("|") && lines[i + 1] && /^\|?[-| :]+\|?$/.test(lines[i + 1].trim())) {
      const tableLines = [];
      while (i < lines.length && lines[i].includes("|")) {
        tableLines.push(lines[i]);
        i++;
      }
      blocks.push({ type: "table", lines: tableLines });
      continue;
    }

    // ── Badge line (FR-001 | ...)
    if (isBadgeLine(line)) {
      blocks.push({ type: "badge", line: line.trim() });
      i++;
      continue;
    }

    // ── Ordered / unordered list
    const listMatch = line.match(/^(\s*)([-*+]|\d+\.)\s+(.+)/);
    if (listMatch) {
      const listItems = [];
      const parseListAt = (startIndent) => {
        const items = [];
        while (i < lines.length) {
          const cur = lines[i];
          if (!cur.trim()) { i++; break; }
          const m = cur.match(/^(\s*)([-*+]|\d+\.)\s+(.+)/);
          if (!m) break;
          const indent = m[1].length;
          if (indent < startIndent) break;
          if (indent === startIndent) {
            items.push({ type: "item", text: m[3], ordered: /\d+\./.test(m[2]) });
            i++;
            // Look ahead for sub-list
            if (i < lines.length) {
              const next = lines[i];
              const nm = next.match(/^(\s*)([-*+]|\d+\.)\s+/);
              if (nm && nm[1].length > startIndent) {
                const sub = parseListAt(nm[1].length);
                items.push({ type: "sublist", items: sub.items, ordered: sub.ordered });
              }
            }
          } else {
            break;
          }
        }
        return { items, ordered: /\d+\./.test(listMatch[2]) };
      };
      const indent = listMatch[1].length;
      const result = parseListAt(indent);
      blocks.push({ type: "list", items: result.items, ordered: result.ordered });
      continue;
    }

    // ── Paragraph (plain text)
    const para = [];
    while (
      i < lines.length &&
      lines[i].trim() &&
      !lines[i].match(/^#{1,6}\s/) &&
      !lines[i].trim().startsWith("```") &&
      !lines[i].trim().startsWith(">") &&
      !lines[i].match(/^(\s*)([-*+]|\d+\.)\s/) &&
      !lines[i].includes("|") &&
      !/^[-*_]{3,}$/.test(lines[i].trim()) &&
      !/^={3,}$/.test(lines[i].trim()) &&
      !isBadgeLine(lines[i])
    ) {
      para.push(lines[i].trim());
      i++;
    }
    if (para.length) {
      blocks.push({ type: "paragraph", text: para.join(" ") });
    }
  }

  return blocks;
}

/* ─── Heading styles ─── */
const headingStyles = {
  1: {
    fontSize: "1.7rem",
    fontWeight: 800,
    color: TOKEN.h1,
    marginTop: 32,
    marginBottom: 12,
    borderBottom: `3px solid ${TOKEN.h2}`,
    paddingBottom: 8,
    letterSpacing: "-0.02em",
    fontFamily: TOKEN.fontDisplay,
  },
  2: {
    fontSize: "1.35rem",
    fontWeight: 700,
    color: TOKEN.h2,
    marginTop: 28,
    marginBottom: 10,
    borderBottom: `2px solid #bfdbfe`,
    paddingBottom: 6,
    letterSpacing: "-0.01em",
    fontFamily: TOKEN.fontDisplay,
  },
  3: {
    fontSize: "1.1rem",
    fontWeight: 700,
    color: TOKEN.h3,
    marginTop: 22,
    marginBottom: 8,
    fontFamily: TOKEN.fontDisplay,
  },
  4: {
    fontSize: "0.97rem",
    fontWeight: 700,
    color: TOKEN.h4,
    marginTop: 16,
    marginBottom: 6,
    fontFamily: TOKEN.fontDisplay,
    textTransform: "uppercase",
    letterSpacing: "0.05em",
  },
  5: {
    fontSize: "0.9rem",
    fontWeight: 600,
    color: TOKEN.h5,
    marginTop: 12,
    marginBottom: 4,
    fontFamily: TOKEN.fontDisplay,
  },
  6: {
    fontSize: "0.85rem",
    fontWeight: 600,
    color: TOKEN.muted,
    marginTop: 10,
    marginBottom: 4,
    fontFamily: TOKEN.fontDisplay,
    textTransform: "uppercase",
    letterSpacing: "0.06em",
  },
};

/* ─── Block renderer ─── */
function renderBlock(block, idx) {
  switch (block.type) {
    case "heading": {
      const style = headingStyles[block.level] || headingStyles[6];
      const Tag = `h${block.level}`;
      return (
        <Tag key={idx} style={{ ...style, margin: `${style.marginTop}px 0 ${style.marginBottom}px` }}>
          {block.level <= 4
            ? <span dangerouslySetInnerHTML={{ __html: parseInline(block.text) }} />
            : block.text}
        </Tag>
      );
    }
    case "paragraph":
      return (
        <p
          key={idx}
          style={{
            color: TOKEN.body,
            fontSize: "0.9rem",
            fontFamily: TOKEN.fontBody,
            lineHeight: 1.75,
            margin: "8px 0",
          }}
          dangerouslySetInnerHTML={{ __html: parseInline(block.text) }}
        />
      );
    case "mermaid":
      return <MermaidBlock key={idx} code={block.code} />;
    case "code":
      return <CodeBlock key={idx} lang={block.lang} code={block.code} />;
    case "table":
      return <span key={idx}>{renderTable(block.lines)}</span>;
    case "list":
      return <ListBlock key={idx} items={block.items} ordered={block.ordered} />;
    case "blockquote":
      return (
        <blockquote
          key={idx}
          style={{
            margin: "14px 0",
            padding: "10px 16px",
            background: TOKEN.blockquoteBg,
            borderLeft: `4px solid ${TOKEN.blockquoteBorder}`,
            borderRadius: "0 8px 8px 0",
            color: TOKEN.body,
            fontFamily: TOKEN.fontBody,
            fontSize: "0.9rem",
            lineHeight: 1.7,
          }}
        >
          {block.lines.map((l, li) => (
            <p
              key={li}
              style={{ margin: "3px 0" }}
              dangerouslySetInnerHTML={{ __html: parseInline(l) }}
            />
          ))}
        </blockquote>
      );
    case "badge":
      return <BadgeLine key={idx} line={block.line} />;
    case "hr":
      return <HR key={idx} />;
    default:
      return null;
  }
}

/* ─── Public component ─── */
export default function LLMOutputRenderer({ text, phase }) {
  if (!text) {
    return (
      <p
        style={{
          color: TOKEN.muted,
          fontFamily: TOKEN.fontBody,
          fontSize: "0.9rem",
          padding: "32px 0",
          textAlign: "center",
        }}
      >
        No output yet. Run the previous phase to generate artifacts.
      </p>
    );
  }

  // For requirement phase: if it's HTML, sanitize and render directly with enhanced styles
  if (
    phase === "requirement" &&
    /<\/?(div|h[1-6]|p|ul|ol|li|section|article|table)[^>]*>/i.test(text)
  ) {
    return (
      <div
        style={{
          fontFamily: TOKEN.fontBody,
          fontSize: "0.9rem",
          color: TOKEN.body,
          lineHeight: 1.75,
        }}
        className="llm-html-output"
        dangerouslySetInnerHTML={{
          __html: text.replace(/<script[\s\S]*?>[\s\S]*?<\/script>/gi, ""),
        }}
      />
    );
  }

  const blocks = parseBlocks(text);

  return (
    <>
      {/* Google Fonts import */}
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

        .llm-output-root {
          font-family: ${TOKEN.fontBody};
          color: ${TOKEN.body};
          line-height: 1.7;
          word-break: break-word;
        }

        /* Enhanced HTML output styles */
        .llm-html-output h1 { font-size: 1.7rem; font-weight: 800; color: ${TOKEN.h1}; borderBottom: 3px solid #38bdf8; padding-bottom: 8px; margin: 28px 0 12px; font-family: ${TOKEN.fontDisplay}; }
        .llm-html-output h2 { font-size: 1.35rem; font-weight: 700; color: ${TOKEN.h2}; borderBottom: 2px solid #1e40af; padding-bottom: 6px; margin: 24px 0 10px; font-family: ${TOKEN.fontDisplay}; }
        .llm-html-output h3 { font-size: 1.1rem; font-weight: 700; color: ${TOKEN.h3}; margin: 20px 0 8px; font-family: ${TOKEN.fontDisplay}; }
        .llm-html-output h4 { font-size: 0.97rem; font-weight: 700; color: ${TOKEN.h4}; text-transform: uppercase; letter-spacing: 0.05em; margin: 16px 0 6px; font-family: ${TOKEN.fontDisplay}; }
        .llm-html-output p  { margin: 7px 0; }
        .llm-html-output ul, .llm-html-output ol { padding-left: 22px; margin: 8px 0; }
        .llm-html-output li { margin-bottom: 4px; }
        .llm-html-output strong { font-weight: 700; color: ${TOKEN.h1}; }
        .llm-html-output code { font-family: ${TOKEN.fontMono}; background: "rgba(255,255,255,0.06)",: ${TOKEN.codeBg}; color: ${TOKEN.code}; padding: 2px 6px; border-radius: 4px; font-size: 0.85em; }
        .llm-html-output table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 0.875rem; }
        .llm-html-output th { background: "rgba(255,255,255,0.06)",: ${TOKEN.tableHeaderBg}; font-weight: 700; color: ${TOKEN.h2}; padding: 9px 13px; text-align: left; border-bottom: 2px solid ${TOKEN.tableBorder}; text-transform: uppercase; font-size: 0.78rem; letter-spacing: 0.04em; }
        .llm-html-output td { padding: 8px 13px; border-bottom: 1px solid ${TOKEN.tableBorder}; }
        .llm-html-output tr:nth-child(even) { background: "rgba(255,255,255,0.06)",: ${TOKEN.tableStripeBg}; }
      `}</style>
      <div className="llm-output-root">
        {blocks.map((block, i) => renderBlock(block, i))}
      </div>
    </>
  );
}