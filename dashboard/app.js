const app = document.querySelector("#app");
const navLinks = [...document.querySelectorAll(".nav-link")];
let workspace;
let activeView = "dashboard";
let activeObjectiveId = null;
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
  const renders = { dashboard: renderDashboard, learn: renderLearn, practice: renderPractice, projects: renderProjects, guide: renderGuide };
  renders[view]();
}

function renderDashboard() {
  const readiness = workspace.readiness;
  const curriculum = workspace.curriculum;
  const nextObjective = curriculum.objectives.find((objective) => !objective.complete) || curriculum.objectives[0];
  app.innerHTML = `
    <section class="hero">
      <div><p class="eyebrow">Claude Certified Architect</p><h1>Start at zero. <em>Build real confidence.</em></h1><p class="lede">A guided path from first principles to applied practice, with readiness based on what you demonstrate.</p></div>
      <div class="score-orbit"><strong>${readiness.overall_readiness}%</strong><span>${readinessLabel(readiness.overall_readiness)}</span></div>
    </section>
    <section class="today-grid">
      <article class="focus-panel"><p class="section-label">Next required step · ${nextObjective.id}</p><h2>${nextObjective.title}</h2><p>Read v1.2 page ${nextObjective.guide_pages}, use the official reference, and complete one concrete output.</p><button class="primary" data-open-objective="${nextObjective.id}">Open objective ${nextObjective.id} <span>→</span></button></article>
      <article class="summary-panel"><p class="section-label">Your sequenced syllabus</p><div class="signal"><span>Objectives complete</span><strong>${curriculum.completed}/${curriculum.total}</strong></div><div class="signal"><span>Current domain</span><strong>Domain ${nextObjective.domain}</strong></div><div class="signal"><span>Official authority</span><strong><a href="${workspace.official_guide}" target="_blank">Open v1.2 PDF ↗</a></strong></div><button class="text-button" data-open-document="${workspace.study_plan}">Open dated study plan →</button></article>
    </section>
    <section class="section-heading"><div><p class="section-label">Readiness map</p><h2>Build breadth, then prove it.</h2></div><button class="text-button" data-view-target="practice">Take a baseline <span>→</span></button></section>
    <section class="domain-grid">${workspace.domains.map((domain) => {
      const name = domainNames[domain.domain] || domain.domain.replaceAll("-", " ");
      return `<article class="domain-card"><div class="domain-top"><span>${domain.weight}% exam weight</span><b>${domain.study_completion}%</b></div><h3>${name}</h3><div class="meter"><span style="width:${domain.study_completion}%"></span></div><p>${domain.objectives_complete}/${domain.objectives_total} objectives complete</p></article>`;
    }).join("")}</section>
    <section class="momentum"><div><p class="section-label">Consistency</p><h2>${workspace.repository.recent_commits_7d} commits this week</h2><p>Your dashboard updates from your real repository activity, results, and completed work.</p></div><div class="commit-mark">${workspace.repository.total_commits}</div></section>`;
  bindCommonActions();
}

function renderLearn() {
  const domains = workspace.curriculum.domains.map((domain) => `
    <article class="curriculum-domain">
      <div class="curriculum-domain-header">
        <div><p class="section-label">Domain ${domain.id} · ${domain.weight}% of exam</p><h2>${domain.name}</h2></div>
        <span>${domain.objectives.filter((objective) => objective.complete).length}/${domain.objectives.length} complete</span>
      </div>
      <div class="lesson-list">${domain.objectives.map((objective) => `
        <button class="lesson-row ${objective.complete ? "complete" : ""}" data-open-objective="${objective.id}">
          <span class="lesson-number">${objective.complete ? "✓" : objective.sequence}</span>
          <span>${objective.id} · ${objective.title}<small>Guide page ${objective.guide_pages} · ${objective.reference}</small></span>
          <small>${objective.practice}</small><b>→</b>
        </button>`).join("")}
      </div>
    </article>`).join("");
  const exercises = workspace.documents.filter((document) => document.group === "Exercises");
  const projects = workspace.documents.filter((document) => document.group === "Projects");
  app.innerHTML = `<section class="page-intro"><p class="eyebrow">Exam-aligned curriculum</p><h1>Follow one objective. <em>Complete one proof.</em></h1><p class="lede">The sequence contains all 30 v1.2 task statements in blueprint order. Each row links the exact official-guide pages, an implementation reference, and a required hands-on output.</p><div class="guide-actions"><a class="secondary" href="${workspace.official_guide}" target="_blank">Open official v1.2 guide</a><button class="secondary" data-open-document="${workspace.study_plan}">Open dated study plan</button></div></section><section class="curriculum-list">${domains}</section><section class="resource-strip"><div><p class="section-label">Apply what you learn</p><h2>Practice and projects</h2></div><div>${[...exercises, ...projects].map((document) => `<button class="resource-link" data-open-document="${document.path}">${document.title}<b>→</b></button>`).join("") || "<p class=\"muted\">Practice materials will appear here.</p>"}</div></section>`;
  bindCommonActions();
}

function renderObjective(objectiveId) {
  const objective = workspace.curriculum.objectives.find((item) => item.id === objectiveId);
  if (!objective) return;
  activeObjectiveId = objectiveId;
  const previous = workspace.curriculum.objectives.find((item) => item.sequence === objective.sequence - 1);
  const next = workspace.curriculum.objectives.find((item) => item.sequence === objective.sequence + 1);
  const domain = workspace.curriculum.domains.find((item) => item.id === objective.domain);
  const lesson = workspace.documents.find((document) => document.path.endsWith(`/${objective.lesson}`) && document.path.includes(`/domains/${domain.directory}/`));
  app.innerHTML = `
    <section class="objective-header">
      <button class="back-button" data-view-target="learn">← Full curriculum</button>
      <p class="section-label">Domain ${domain.id} · ${domain.weight}% · Step ${objective.sequence} of ${workspace.curriculum.total}</p>
      <h1>${objective.id} · ${objective.title}</h1>
      <div class="objective-progress"><span style="width:${(objective.sequence / workspace.curriculum.total) * 100}%"></span></div>
    </section>
    <section class="objective-summary">
      <p class="section-label">Plain-English rule</p><h2>${objective.summary}</h2>
      <div class="objective-study-columns">
        <div><h3>Know</h3><ul>${objective.know.map((entry) => `<li>${entry}</li>`).join("")}</ul></div>
        <div><h3>Be able to</h3><ul>${objective.skills.map((entry) => `<li>${entry}</li>`).join("")}</ul></div>
        <div><h3>Common trap</h3><p>${objective.trap}</p><h3>Self-check</h3><p>${objective.check}</p></div>
      </div>
    </section>
    <section class="objective-grid">
      <article class="objective-card"><p class="section-label">1 · Read the authority</p><h2>Official guide</h2><p>Open displayed page <strong>${objective.guide_pages}</strong> of v1.2. Read only the objective's Knowledge and Skills sections.</p><a class="primary" href="${workspace.official_guide}#page=${objective.guide_pages.split("-")[0]}" target="_blank">Open guide page ${objective.guide_pages} ↗</a></article>
      <article class="objective-card"><p class="section-label">2 · Learn implementation</p><h2>${objective.reference}</h2><p>Use this official documentation for implementation details after reading the exam objective.</p><a class="primary" href="${objective.reference_url}" target="_blank">Open reference ↗</a></article>
      <article class="objective-card"><p class="section-label">3 · Produce proof</p><h2>Hands-on output</h2><p>${objective.practice}</p>${lesson ? `<button class="secondary" data-open-document="${lesson.path}">Open aligned lesson</button>` : ""}</article>
    </section>
    <section class="objective-completion">
      <div><p class="section-label">Completion check</p><h2>Can you explain what, when, and why?</h2><p>Mark complete only after you can solve a fresh scenario and reject one plausible wrong alternative.</p></div>
      <button class="${objective.complete ? "secondary" : "primary"}" data-complete-objective="${objective.id}" data-complete="${!objective.complete}">${objective.complete ? "✓ Completed · undo" : "Mark objective complete"}</button>
    </section>
    <section class="objective-navigation"><button class="secondary" data-open-objective="${previous?.id || objective.id}" ${previous ? "" : "disabled"}>← Previous</button><span>${objective.sequence}/${workspace.curriculum.total}</span><button class="primary" data-open-objective="${next?.id || objective.id}" ${next ? "" : "disabled"}>Next objective →</button></section>`;
  bindCommonActions();
}

function renderGuide() {
  const guide = workspace.curriculum;
  const domainNamesById = Object.fromEntries(guide.domains.map((domain) => [domain.id, domain.name]));
  const format = guide.exam_reference.format.map((entry) => `<div class="signal"><span>${entry.label}</span><strong>${entry.value}</strong></div>`).join("");
  const scenarios = guide.scenarios.map((scenario) => `<article class="reference-card"><span class="scenario-number">${scenario.id}</span><p class="section-label">${scenario.domains.map((id) => domainNamesById[id]).join(" · ")}</p><h2>${scenario.name}</h2><p>${scenario.summary}</p><h3>Practice output</h3><p>${scenario.practice}</p></article>`).join("");
  const exercises = guide.preparation_exercises.map((exercise) => `<article class="reference-card exercise-card"><p class="section-label">Exercise ${exercise.id} · Guide pages ${exercise.page}</p><h2>${exercise.name}</h2><p>${exercise.output}</p><small>Objectives ${exercise.objectives.join(", ")}</small><button class="text-button" data-open-objective="${exercise.objectives[0]}">Start this exercise path →</button></article>`).join("");
  app.innerHTML = `
    <section class="page-intro">
      <p class="eyebrow">Authoritative structure · v1.2</p>
      <h1>Use the guide as a syllabus. <em>Not as a guessing list.</em></h1>
      <p class="lede">This page consolidates the exam blueprint, six scenarios, preparation exercises, scope, and policies. The linked PDF remains authoritative if program details change.</p>
      <div class="guide-actions"><a class="primary" href="${workspace.official_guide}" target="_blank">Open full official guide ↗</a><button class="secondary" data-open-document="${workspace.study_plan}">Open 9-hour study plan</button></div>
    </section>
    <section class="reference-layout">
      <article class="reference-panel"><p class="section-label">Exam format</p><h2>What the test looks like</h2>${format}</article>
      <article class="reference-panel"><p class="section-label">Blueprint</p><h2>Five weighted domains</h2>${guide.domains.map((domain) => `<div class="weight-row"><span>${domain.id} · ${domain.name}</span><b>${domain.weight}%</b><div class="meter"><span style="width:${domain.weight * 3}%"></span></div></div>`).join("")}</article>
    </section>
    <section class="section-heading guide-section-heading"><div><p class="section-label">Four scenarios are selected from six</p><h2>Know all six contexts</h2></div></section>
    <section class="reference-grid">${scenarios}</section>
    <section class="section-heading guide-section-heading"><div><p class="section-label">Applied preparation</p><h2>Four official preparation exercises</h2></div></section>
    <section class="reference-grid">${exercises}</section>
    <section class="reference-layout">
      <article class="reference-panel scope-panel"><p class="section-label">Explicitly in scope</p><h2>Study these</h2><ul>${guide.exam_reference.in_scope.map((entry) => `<li>${entry}</li>`).join("")}</ul></article>
      <article class="reference-panel scope-panel"><p class="section-label">Explicitly out of scope</p><h2>Do not over-invest</h2><ul>${guide.exam_reference.out_of_scope.map((entry) => `<li>${entry}</li>`).join("")}</ul></article>
    </section>
    <section class="policy-notice"><p class="section-label">Logistics, scoring, privacy, and conduct</p><h2>Use the official guide for final policy decisions</h2><ul>${guide.exam_reference.policies.map((entry) => `<li>${entry}</li>`).join("")}</ul><p>Scoring, scheduling, ID, accommodations, appeal, cancellation, retake, and NDA details change independently of the technical syllabus. Verify Sections 10–16 in the linked v1.2 PDF and the current booking provider before exam day.</p></section>`;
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
  const scenarios = workspace.curriculum.scenarios;
  const projectCards = scenarios.map((scenario) => {
    const linkedObjectives = workspace.curriculum.objectives.filter((objective) => scenario.domains.includes(objective.domain));
    const complete = linkedObjectives.filter((objective) => objective.complete).length;
    const percentage = Math.round((complete / linkedObjectives.length) * 100);
    return `<article class="project-card"><span class="project-number">0${scenario.id}</span><p class="section-label">${scenario.domains.join(" · ")} · ${percentage}% prerequisites complete</p><h2>${scenario.name}</h2><p>${scenario.summary}</p><div class="meter"><span style="width:${percentage}%"></span></div><h3>Required project evidence</h3><p>${scenario.practice}</p><button class="text-button" data-open-objective="${linkedObjectives.find((objective) => !objective.complete)?.id || linkedObjectives[0].id}">Open next prerequisite <span>→</span></button></article>`;
  }).join("");
  const actualBriefs = workspace.documents.filter((document) => document.group === "Projects");
  app.innerHTML = `<section class="page-intro"><p class="eyebrow">Six scenario capstones</p><h1>Projects turn knowledge <em>into judgment.</em></h1><p class="lede">The six official contexts become a complete hands-on portfolio. Each project is linked to its prerequisite objectives and only counts as ready after those concepts are demonstrated.</p></section><section class="project-grid">${projectCards}</section><section class="resource-strip"><div><p class="section-label">Detailed briefs</p><h2>Repository project files</h2></div><div>${actualBriefs.map((document) => `<button class="resource-link" data-open-document="${document.path}">${document.title}<b>→</b></button>`).join("") || "<p class=\"muted\">Create additional detailed briefs as you begin each capstone.</p>"}</div></section>`;
  bindCommonActions();
}

async function renderPractice() {
  if (!examState.data) {
    const sets = workspace.practice_sets;
    app.innerHTML = `<section class="page-intro"><p class="eyebrow">Practice system</p><h1>Test every objective. <em>Review what you miss.</em></h1><p class="lede">Start with the five-domain baseline, use original concept drills, complete all 30 objectives, and finish with a full 60-question timed mock. Answers are scored without exposing the key in the browser.</p></section>
      <section class="practice-mode-grid">${sets.map((set) => `<article class="practice-mode"><p class="section-label">${set.questions} questions · ${set.minutes} min</p><h2>${set.label}</h2><p>${set.description}</p><button class="primary" data-start-practice="${set.name}">Start ${set.label}</button></article>`).join("")}
      <article class="practice-mode review-mode"><p class="section-label">Automatic spaced repetition</p><h2>Due Objective Review</h2><p>Questions are selected from missed or incomplete objectives. Misses are scheduled for review after 1, 3, then 7 days.</p><button class="secondary" data-start-practice="due-review">Start due review</button></article></section>`;
    document.querySelectorAll("[data-start-practice]").forEach((button) => button.addEventListener("click", () => startPractice(button.dataset.startPractice)));
    bindCommonActions();
    return;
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
    const results = await request("/api/mock-exam/submit", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ exam_name: examState.data.exam_name, answers: examState.answers, question_numbers: examState.data.questions.map((question) => question.question_number), elapsed_seconds: elapsedSeconds }) });
    workspace = await request("/api/overview");
    examState = { data: null, index: 0, answers: {}, startedAt: null };
    const breakdown = Object.entries(results.by_domain).map(([domain, score]) => `<div class="result-domain"><span>Domain ${domain}</span><b>${score.percentage}%</b><small>${score.correct}/${score.total} correct</small></div>`).join("");
    const misses = results.missed_objectives?.length ? `<section class="missed-objectives"><p class="section-label">Automatically scheduled</p><h2>Review these objectives next</h2>${results.missed_objectives.map((objective) => `<button class="secondary" data-open-objective="${objective}">Objective ${objective}</button>`).join("")}</section>` : `<section class="missed-objectives"><h2>No missed objectives in this attempt.</h2></section>`;
    app.innerHTML = `<section class="result"><p class="eyebrow">Practice complete</p><h1>${results.percentage}%</h1><p class="lede">${results.total_correct} of ${results.total_questions} correct · ${results.time_minutes} minutes</p><div class="result-grid">${breakdown}</div>${misses}<button class="primary" data-view-target="dashboard">Return to dashboard <span>→</span></button></section>`;
    bindCommonActions();
  } catch (error) { renderError(error.message); }
}

async function startPractice(examName) {
  app.innerHTML = document.querySelector("#loading").innerHTML;
  try {
    examState = { data: await request(`/api/mock-exam?exam=${encodeURIComponent(examName)}`), index: 0, answers: {}, startedAt: Date.now() };
    renderPractice();
  } catch (error) { renderError(error.message); }
}

function renderError(message) { app.innerHTML = `<section class="loading error"><h2>Could not open this view</h2><p>${message}</p><button class="primary" data-view-target="dashboard">Return to dashboard</button></section>`; bindCommonActions(); }

function bindCommonActions() {
  document.querySelectorAll("[data-view-target]").forEach((button) => button.addEventListener("click", () => setView(button.dataset.viewTarget)));
  document.querySelectorAll("[data-open-document]").forEach((button) => button.addEventListener("click", () => openDocument(button.dataset.openDocument)));
  document.querySelectorAll("[data-open-objective]").forEach((button) => button.addEventListener("click", () => renderObjective(button.dataset.openObjective)));
  document.querySelectorAll("[data-complete-objective]").forEach((button) => button.addEventListener("click", async () => {
    const objectiveId = button.dataset.completeObjective;
    const complete = button.dataset.complete === "true";
    try {
      workspace.curriculum = await request("/api/curriculum/complete", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ objective_id: objectiveId, complete }) });
      renderObjective(objectiveId);
    } catch (error) { renderError(error.message); }
  }));
}

navLinks.forEach((link) => link.addEventListener("click", () => setView(link.dataset.view)));
document.querySelector(".brand").addEventListener("click", (event) => { event.preventDefault(); setView("dashboard"); });
(async () => { app.innerHTML = document.querySelector("#loading").innerHTML; try { workspace = await request("/api/overview"); document.querySelector("#status-text").textContent = "Workspace connected"; renderDashboard(); } catch (error) { renderError(error.message); } })();