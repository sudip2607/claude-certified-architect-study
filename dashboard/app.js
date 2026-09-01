const app = document.querySelector("#app");
const navLinks = [...document.querySelectorAll(".nav-link")];
let workspace;
let activeView = "dashboard";
let examState = { data: null, index: 0, answers: {}, startedAt: null };

const domainNames = {
  "01-agentic-architecture": "Agentic Architecture",
  "02-claude-code-config": "Tool Design & MCP Integration",
  "03-prompt-engineering": "Claude Code Configuration & Workflows",
  "04-tool-design-mcp": "Prompt Engineering & Structured Output",
  "05-context-management": "Context Management",
};

async function request(path, options) {
  const response = await fetch(path, options);
  const body = await response.json();
  if (!response.ok) throw new Error(body.error || "Request failed");
  return body;
}

function escapeHtml(value) {
  return value.replace(/[&<>"]/g, (character) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[character]);
}

function markdownToHtml(markdown) {
  const codeBlocks = [];
  let html = escapeHtml(markdown).replace(/```[\s\S]*?```/g, (block) => {
    const content = block.replace(/^```[^\n]*\n?|```$/g, "");
    codeBlocks.push(`<pre><code>${content}</code></pre>`);
    return `@@CODE${codeBlocks.length - 1}@@`;
  });
  html = html
    .replace(/^### (.*)$/gm, "<h3>$1</h3>")
    .replace(/^## (.*)$/gm, "<h2>$1</h2>")
    .replace(/^# (.*)$/gm, "<h1>$1</h1>")
    .replace(/^---$/gm, "<hr>")
    .replace(/(?:^[-*] .*(?:\n|$))+/gm, (list) => {
      const items = list.trim().split("\n").map((line) => `<li>${line.slice(2)}</li>`).join("");
      return `<ul>${items}</ul>`;
    })
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/\n{2,}/g, "</p><p>")
    .replace(/\n/g, "<br>");
  html = `<p>${html}</p>`;
  html = html.replace(/<p>(<h[1-3]>)/g, "$1").replace(/(<\/h[1-3]>)<\/p>/g, "$1");
  html = html.replace(/<p>(<pre>)/g, "$1").replace(/(<\/pre>)<\/p>/g, "$1");
  html = html.replace(/<p>(<ul>)/g, "$1").replace(/(<\/ul>)<\/p>/g, "$1");
  return html.replace(/@@CODE(\d+)@@/g, (_, index) => codeBlocks[index]);
}

function readinessLabel(score) {
  if (!workspace.readiness.has_learning_evidence) return "Not assessed yet";
  if (score >= 85) return "Ready to schedule";
  if (score >= 70) return "On track";
  return "Foundation phase";
}

function setView(view) {
  activeView = view;
  navLinks.forEach((link) => link.classList.toggle("active", link.dataset.view === view));
  const renders = { dashboard: renderDashboard, learn: renderLearn, practice: renderPractice, projects: renderProjects };
  renders[view]();
}

function renderDashboard() {
  const readiness = workspace.readiness;
  const nextDocument = workspace.documents.find((document) => document.path.includes("00-start-from-zero")) || workspace.documents[0];
  app.innerHTML = `
    <section class="hero">
      <div><p class="eyebrow">Claude Certified Architect</p><h1>Start at zero. <em>Build real confidence.</em></h1><p class="lede">A guided path from first principles to applied practice, with readiness based on what you demonstrate.</p></div>
      <div class="score-orbit"><strong>${readiness.overall_readiness}%</strong><span>${readinessLabel(readiness.overall_readiness)}</span></div>
    </section>
    <section class="today-grid">
      <article class="focus-panel"><p class="section-label">Begin here</p><h2>${nextDocument.title}</h2><p>No background knowledge assumed. Learn the vocabulary and mental model before the technical details.</p><button class="primary" data-open-document="${nextDocument.path}">Start the first lesson <span>→</span></button></article>
      <article class="summary-panel"><p class="section-label">What these numbers mean</p><div class="signal"><span>Curriculum published</span><strong>${readiness.curriculum_score}%</strong></div><div class="signal"><span>Learning evidence</span><strong>${readiness.has_learning_evidence ? "Recorded" : "Not assessed"}</strong></div><div class="signal"><span>Mock-exam average</span><strong>${readiness.mock_exam_score ? `${readiness.mock_exam_score}%` : "Not taken"}</strong></div></article>
    </section>
    <section class="section-heading"><div><p class="section-label">Readiness map</p><h2>Build breadth, then prove it.</h2></div><button class="text-button" data-view-target="practice">Take a baseline <span>→</span></button></section>
    <section class="domain-grid">${workspace.domains.map((domain) => {
      const name = domainNames[domain.domain] || domain.domain.replaceAll("-", " ");
      return `<article class="domain-card"><div class="domain-top"><span>${domain.weight}% exam weight</span><b>${domain.study_completion}%</b></div><h3>${name}</h3><div class="meter"><span style="width:${domain.study_completion}%"></span></div><p>Curriculum published · ${domain.exercises_complete} exercises complete</p></article>`;
    }).join("")}</section>
    <section class="momentum"><div><p class="section-label">Consistency</p><h2>${workspace.repository.recent_commits_7d} commits this week</h2><p>Your dashboard updates from your real repository activity, results, and completed work.</p></div><div class="commit-mark">${workspace.repository.total_commits}</div></section>`;
  bindCommonActions();
}

function renderLearn() {
  const domains = Object.entries(domainNames).map(([directory, name]) => {
    const documents = workspace.documents
      .filter((document) => document.path.startsWith(`domains/${directory}/`))
      .sort((first, second) => first.path.localeCompare(second.path, undefined, { numeric: true }));
    const overview = documents.find((document) => document.path.endsWith("/START_HERE.md"));
    const lessons = documents.filter((document) => document !== overview);
    const weight = workspace.domains.find((domain) => domain.domain === directory)?.weight;
    return `<article class="curriculum-domain"><div class="curriculum-domain-header"><div><p class="section-label">Domain ${directory.slice(0, 2)} · ${weight}% of exam</p><h2>${name}</h2></div>${overview ? `<button class="overview-button" data-open-document="${overview.path}">View domain map →</button>` : ""}</div><div class="lesson-list">${lessons.map((document, index) => `<button class="lesson-row" data-open-document="${document.path}"><span class="lesson-number">${String(index + 1).padStart(2, "0")}</span><span>${document.title.replace(/^\d+ /, "")}</span><small>${index === 0 ? "Start here" : "Next lesson"}</small><b>→</b></button>`).join("") || "<p class=\"muted\">Lessons are being added to this domain.</p>"}</div></article>`;
  }).join("");
  const exercises = workspace.documents.filter((document) => document.group === "Exercises");
  const projects = workspace.documents.filter((document) => document.group === "Projects");
  app.innerHTML = `<section class="page-intro"><p class="eyebrow">Your curriculum</p><h1>One path at a time. <em>No scavenger hunt.</em></h1><p class="lede">Begin with the foundation, then work through each domain in exam-weighted order. Domain maps are available when you need the wider picture.</p></section><section class="curriculum-list">${domains}</section><section class="resource-strip"><div><p class="section-label">Apply what you learn</p><h2>Practice and projects</h2></div><div>${[...exercises, ...projects].map((document) => `<button class="resource-link" data-open-document="${document.path}">${document.title}<b>→</b></button>`).join("") || "<p class=\"muted\">Practice materials will appear here.</p>"}</div></section>`;
  bindCommonActions();
}

async function openDocument(path) {
  app.innerHTML = document.querySelector("#loading").innerHTML;
  try {
    const documentData = await request(`/api/document?path=${encodeURIComponent(path)}`);
    const documentMeta = workspace.documents.find((document) => document.path === path);
    app.innerHTML = `<section class="reader-header"><button class="back-button" data-view-target="learn">← Library</button><p class="section-label">${documentMeta?.group || "Study material"}</p></section><article class="reader">${markdownToHtml(documentData.content)}</article>`;
    bindCommonActions();
  } catch (error) { renderError(error.message); }
}

function renderProjects() {
  app.innerHTML = `<section class="page-intro"><p class="eyebrow">Hands-on work</p><h1>Projects turn knowledge <em>into judgment.</em></h1><p class="lede">Use these briefs to practice the patterns that the certification expects you to recognize and build.</p></section><section class="project-grid">${workspace.projects.map((project, index) => {
    const brief = workspace.documents.find((document) => document.path.includes(project.name));
    return `<article class="project-card"><span class="project-number">0${index + 1}</span><p class="section-label">${project.status.replaceAll("-", " ")}</p><h2>${project.name.replaceAll("-", " ")}</h2><div class="meter"><span style="width:${project.completion}%"></span></div><p>${project.completion}% complete</p>${brief ? `<button class="text-button" data-open-document="${brief.path}">Open brief <span>→</span></button>` : ""}</article>`;
  }).join("") || "<p class=\"muted\">Project briefs will appear here as they are added.</p>"}</section>`;
  bindCommonActions();
}

async function renderPractice() {
  if (!examState.data) {
    app.innerHTML = document.querySelector("#loading").innerHTML;
    try { examState.data = await request("/api/mock-exam?exam=mock-1-50q"); } catch (error) { renderError(error.message); return; }
  }
  const { data, index, answers } = examState;
  const question = data.questions[index];
  const selected = answers[question.question_number] || (question.type === "multiple-select" ? [] : "");
  const choiceType = question.type === "multiple-select" ? "checkbox" : "radio";
  app.innerHTML = `<section class="exam-shell"><div class="exam-top"><button class="back-button" data-view-target="dashboard">← Dashboard</button><span>Baseline mock · ${data.time_limit_minutes} min</span></div><div class="exam-progress"><span style="width:${((index + 1) / data.total_questions) * 100}%"></span></div><div class="exam-count">Question ${index + 1} of ${data.total_questions}<span>${question.domain} · ${question.type.replace("-", " ")}</span></div><article class="question-card">${question.scenario ? `<p class="scenario">${question.scenario}</p>` : ""}<h1>${question.question}</h1><form id="answer-form">${Object.entries(question.options).map(([key, option]) => `<label class="option ${Array.isArray(selected) ? selected.includes(key) ? "chosen" : "" : selected === key ? "chosen" : ""}"><input type="${choiceType}" name="answer" value="${key}" ${Array.isArray(selected) ? selected.includes(key) ? "checked" : "" : selected === key ? "checked" : ""}><b>${key}</b><span>${option}</span></label>`).join("")}</form></article><div class="exam-actions"><button class="secondary" id="previous" ${index === 0 ? "disabled" : ""}>← Previous</button><span>${Object.keys(answers).length} answered</span><button class="primary" id="next">${index === data.questions.length - 1 ? "Submit exam" : "Next question →"}</button></div></section>`;
  document.querySelector("#answer-form").addEventListener("change", storeAnswer);
  document.querySelector("#previous").addEventListener("click", () => { examState.index--; renderPractice(); });
  document.querySelector("#next").addEventListener("click", () => index === data.questions.length - 1 ? submitExam() : (examState.index++, renderPractice()));
  if (!examState.startedAt) examState.startedAt = Date.now();
  bindCommonActions();
}

function storeAnswer() {
  const question = examState.data.questions[examState.index];
  const selected = [...document.querySelectorAll("input[name=answer]:checked")].map((input) => input.value);
  examState.answers[question.question_number] = question.type === "multiple-select" ? selected : (selected[0] || "");
  renderPractice();
}

async function submitExam() {
  const elapsedSeconds = Math.round((Date.now() - examState.startedAt) / 1000);
  app.innerHTML = document.querySelector("#loading").innerHTML;
  try {
    const results = await request("/api/mock-exam/submit", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ exam_name: examState.data.exam_name, answers: examState.answers, elapsed_seconds: elapsedSeconds }) });
    workspace = await request("/api/overview");
    examState = { data: null, index: 0, answers: {}, startedAt: null };
    const breakdown = Object.entries(results.by_domain).map(([domain, score]) => `<div class="result-domain"><span>Domain ${domain}</span><b>${score.percentage}%</b><small>${score.correct}/${score.total} correct</small></div>`).join("");
    app.innerHTML = `<section class="result"><p class="eyebrow">Mock exam complete</p><h1>${results.percentage}%</h1><p class="lede">${results.total_correct} of ${results.total_questions} correct · ${results.time_minutes} minutes</p><div class="result-grid">${breakdown}</div><button class="primary" data-view-target="dashboard">Return to dashboard <span>→</span></button></section>`;
    bindCommonActions();
  } catch (error) { renderError(error.message); }
}

function renderError(message) { app.innerHTML = `<section class="loading error"><h2>Could not open this view</h2><p>${message}</p><button class="primary" data-view-target="dashboard">Return to dashboard</button></section>`; bindCommonActions(); }

function bindCommonActions() {
  document.querySelectorAll("[data-view-target]").forEach((button) => button.addEventListener("click", () => setView(button.dataset.viewTarget)));
  document.querySelectorAll("[data-open-document]").forEach((button) => button.addEventListener("click", () => openDocument(button.dataset.openDocument)));
}

navLinks.forEach((link) => link.addEventListener("click", () => setView(link.dataset.view)));
document.querySelector(".brand").addEventListener("click", (event) => { event.preventDefault(); setView("dashboard"); });
(async () => { app.innerHTML = document.querySelector("#loading").innerHTML; try { workspace = await request("/api/overview"); document.querySelector("#status-text").textContent = "Workspace connected"; renderDashboard(); } catch (error) { renderError(error.message); } })();