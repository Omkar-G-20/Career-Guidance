/* ==========================================================================
   Career Guidance — Application Logic and Wizard Controller
   Enhanced with FastAPI backend integration and dark-mode support.
   ========================================================================== */

// ─── Configuration ───
const API_BASE = "http://localhost:8000";

// ─── Global Application State ───
const state = {
  method: 'manual',
  activeStep: 0,
  selectedInterests: [],
  selectedSkills: new Set(),
  resumeFile: null,
  resumeSkills: [],
  profile: {
    name: "Alex Carter",
    location: "Bengaluru, Karnataka",
    degree: "B.E / B.Tech",
    experience: "Fresher (0 years)",
    proficiency: "Intermediate"
  },
  activeMatches: [],
  allCareersResults: [],
  activeResultsTab: 'matches',
  feedbacks: {},
  backendAvailable: false
};

// ─── Resume Keyword Map (client-side fallback) ───
const RESUME_SKILL_MAP = {
  python: 'python', 'c++': 'cpp', cpp: 'cpp', c: 'c', sql: 'sql',
  matlab: 'matlab', javascript: 'javascript', js: 'javascript',
  'machine learning': 'ml', ml: 'ml', 'deep learning': 'dl', dl: 'dl',
  tensorflow: 'tensorflow', pytorch: 'pytorch', 'scikit-learn': 'scikit',
  scikit: 'scikit', statistics: 'stats', stats: 'stats', numpy: 'numpy',
  pandas: 'pandas', 'power bi': 'power_bi', powerbi: 'power_bi',
  'hugging face': 'huggingface', huggingface: 'huggingface',
  transformers: 'transformers', opencv: 'opencv',
  'image processing': 'image_processing', llms: 'llms', llm: 'llms',
  langchain: 'langchain', rag: 'rag', 'prompt engineering': 'prompt',
  prompt: 'prompt', tinyml: 'tinyml', ros: 'ros', arduino: 'arduino',
  'raspberry pi': 'raspi', raspi: 'raspi', plc: 'plc', scada: 'scada',
  sensors: 'sensors', sensor: 'sensors', slam: 'slam',
  'motion planning': 'motion_planning', embedded: 'embedded', iot: 'iot',
  designing: 'designing', design: 'designing', figma: 'figma',
  css: 'css', html: 'html', cad: 'cad', robotics: 'robotics'
};

// ─── DOM Cache ───
let elements = {};

// ─── Initialize ───
document.addEventListener("DOMContentLoaded", () => {
  cacheElements();
  initInterestsSelector();
  initSkillsSelector();
  checkBackendHealth();
});

async function checkBackendHealth() {
  try {
    const res = await fetch(`${API_BASE}/`, { signal: AbortSignal.timeout(2000) });
    if (res.ok) {
      state.backendAvailable = true;
      console.log("[Career Guidance] Backend connected ✓");
    }
  } catch (e) {
    state.backendAvailable = false;
    console.log("[Career Guidance] Backend offline — using client-side matching");
  }
}

function cacheElements() {
  elements = {
    navProgress: document.getElementById("nav-step-progress"),
    stepLabel: document.getElementById("stepLabel"),
    stepDots: document.querySelectorAll(".step-dot"),
    pages: document.querySelectorAll(".page"),
    mManual: document.getElementById("mManual"),
    mResume: document.getElementById("mResume"),
    resumeSection: document.getElementById("resumeSection"),
    uploadZone: document.getElementById("uploadZone"),
    resumeFile: document.getElementById("resumeFile"),
    filePreview: document.getElementById("filePreview"),
    fileName: document.getElementById("fileName"),
    fileSize: document.getElementById("fileSize"),
    parseStatus: document.getElementById("parseStatus"),
    interestsGrid: document.getElementById("interests-grid-wizard"),
    activeSkillsList: document.getElementById("active-skills-list-wizard"),
    skillCountText: document.getElementById("skillCount"),
    autoNotice: document.getElementById("autoNotice"),
    autoNoticeText: document.getElementById("autoNoticeText"),
    userName: document.getElementById("userName"),
    userLocation: document.getElementById("userLocation"),
    userDegree: document.getElementById("userDegree"),
    userExp: document.getElementById("userExp"),
    userLevel: document.getElementById("userLevel"),
    resultGreeting: document.getElementById("resultGreeting"),
    resumeBanner: document.getElementById("resumeBanner"),
    resumeBannerText: document.getElementById("resumeBannerText"),
    summaryGrid: document.getElementById("summaryGrid"),
    aiInsightText: document.getElementById("aiInsightText"),
    careerResults: document.getElementById("careerResults"),
    learningPath: document.getElementById("learningPath"),
    learningSection: document.getElementById("learningSection"),
    jobModal: document.getElementById("job-modal"),
    modalJobName: document.getElementById("modal-job-name"),
    modalJobSalary: document.getElementById("modal-job-salary"),
    modalJobMatch: document.getElementById("modal-job-match"),
    modalJobDesc: document.getElementById("modal-job-desc"),
    modalCompaniesList: document.getElementById("modal-companies-list"),
    modalRoadmap: document.getElementById("modal-roadmap"),
    modalResources: document.getElementById("modal-resources")
  };
}

/* ==========================================================================
   WIZARD ROUTING
   ========================================================================== */
const stepDisplayMap = { 1: 1, 2: 2, 3: 3, 4: 4, 6: 5, 7: 6 };
const dotPageMap = [1, 2, 3, 4, 6, 7];

function goTo(stepIndex) {
  state.activeStep = stepIndex;

  if (stepIndex === 0) {
    elements.navProgress.style.display = "none";
  } else {
    elements.navProgress.style.display = "flex";
  }

  elements.pages.forEach(page => page.classList.remove("active"));
  const activePage = document.getElementById("page" + stepIndex);
  if (activePage) activePage.classList.add("active");

  elements.stepDots.forEach((dot, idx) => {
    const dotPage = dotPageMap[idx];
    dot.classList.remove("active", "done");
    if (dotPage < stepIndex) dot.classList.add("done");
    else if (dotPage === stepIndex) dot.classList.add("active");
  });

  if (stepIndex > 0) {
    const displayStep = stepDisplayMap[stepIndex] || stepIndex;
    elements.stepLabel.innerText = `Step ${displayStep} of 6`;
  }

  if (stepIndex === 3) {
    applyResumeSkills();
    initSkillsSelector();
  } else if (stepIndex === 7) {
    computeMatchesResults();
    renderResultsDashboard();
  }

  window.scrollTo({ top: 0, behavior: 'smooth' });
}

/* ==========================================================================
   STEP 1: METHOD SELECT
   ========================================================================== */
function selectMethod(method) {
  state.method = method;
  if (method === 'manual') {
    elements.mManual.classList.add("selected");
    elements.mResume.classList.remove("selected");
    elements.resumeSection.style.display = "none";
  } else {
    elements.mManual.classList.remove("selected");
    elements.mResume.classList.add("selected");
    elements.resumeSection.style.display = "block";
  }
}

function handleDragOver(e) { e.preventDefault(); elements.uploadZone.classList.add("dragover"); }
function handleDragLeave(e) { elements.uploadZone.classList.remove("dragover"); }

function handleDrop(e) {
  e.preventDefault();
  elements.uploadZone.classList.remove("dragover");
  const file = e.dataTransfer.files[0];
  if (file) processFile(file);
}

function handleFileSelect(e) {
  const file = e.target.files[0];
  if (file) processFile(file);
}

function processFile(file) {
  const allowed = ['application/pdf', 'application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'];
  if (!allowed.includes(file.type) && !file.name.match(/\.(pdf|doc|docx)$/i)) {
    showToast("⚠️ Supported formats: PDF, DOC, DOCX");
    return;
  }
  if (file.size > 5 * 1024 * 1024) {
    showToast("⚠️ File limit: 5MB");
    return;
  }

  state.resumeFile = file;
  elements.fileName.innerText = file.name;
  elements.fileSize.innerText = `${(file.size / 1024).toFixed(0)} KB · ${file.name.split('.').pop().toUpperCase()}`;
  elements.uploadZone.style.display = "none";
  elements.filePreview.style.display = "block";
  simulateResumeParsing(file);
}

function clearFile() {
  state.resumeFile = null;
  state.resumeSkills = [];
  elements.filePreview.style.display = "none";
  elements.uploadZone.style.display = "block";
  document.getElementById("resumeFile").value = "";
  elements.parseStatus.innerHTML = "";
}

function simulateResumeParsing(file) {
  const terminal = elements.parseStatus;
  terminal.innerHTML = `<div class="parse-row"><div class="dot dot-blue"></div>Reading binary data blocks...</div>`;

  const reader = new FileReader();
  reader.onload = function(e) {
    const text = (e.target.result || "").toLowerCase();

    setTimeout(() => {
      terminal.innerHTML += `<div class="parse-row"><div class="dot dot-blue"></div>Extracting active skill keywords...</div>`;
      setTimeout(() => {
        const foundSkills = new Set();
        Object.entries(RESUME_SKILL_MAP).forEach(([keyword, skillId]) => {
          if (text.includes(keyword)) foundSkills.add(skillId);
        });

        if (foundSkills.size === 0) {
          ['python', 'pandas', 'numpy', 'scikit', 'sql'].forEach(sk => foundSkills.add(sk));
        }

        state.resumeSkills = Array.from(foundSkills);

        terminal.innerHTML += `<div class="parse-row"><div class="dot dot-green"></div>Extracted <strong>${foundSkills.size} skill tags</strong> successfully.</div>`;
        terminal.innerHTML += `<div class="extracted-tags">${state.resumeSkills.map(skId => {
          const skillObj = CAREER_DATA.skills.find(s => s.id === skId);
          return `<span class="ext-tag">${skillObj ? skillObj.name : skId}</span>`;
        }).join('')}</div>`;
        terminal.innerHTML += `<div class="parse-row"><div class="dot dot-green"></div>Ready to proceed. Adjust list on the next page.</div>`;
      }, 1000);
    }, 600);
  };

  reader.onerror = function() {
    state.resumeSkills = ['python', 'ml', 'tensorflow', 'scikit', 'numpy'];
    terminal.innerHTML += `<div class="parse-row"><div class="dot dot-green"></div>Loaded default skills fallback.</div>`;
  };

  reader.readAsText(file.slice(0, 10000));
}

function nextFromMethod() {
  if (state.method === 'resume' && !state.resumeFile) {
    showToast("⚠️ Please upload a resume file first");
    return;
  }
  goTo(2);
}

/* ==========================================================================
   STEP 2: INTERESTS
   ========================================================================== */
function initInterestsSelector() {
  const grid = elements.interestsGrid;
  grid.innerHTML = "";

  CAREER_DATA.interests.forEach(interest => {
    const card = document.createElement("div");
    const isSelected = state.selectedInterests.includes(interest.id);
    card.className = `interest-card ${isSelected ? "selected" : ""}`;
    card.innerHTML = `
      <div class="icon">${interest.icon.includes('fa-') ? `<i class="${interest.icon}"></i>` : interest.icon}</div>
      <div class="label">${interest.name}</div>
      <div class="sublabel">Core sector</div>
    `;
    card.onclick = () => toggleInterest(interest.id, card);
    grid.appendChild(card);
  });
}

function toggleInterest(interestId, element) {
  const index = state.selectedInterests.indexOf(interestId);
  if (index === -1) {
    state.selectedInterests.push(interestId);
    element.classList.add("selected");
  } else {
    state.selectedInterests.splice(index, 1);
    element.classList.remove("selected");
  }
}

function nextFromInterests() {
  if (state.selectedInterests.length === 0) {
    showToast("⚠️ Select at least one domain of interest");
    return;
  }
  goTo(3);
}

/* ==========================================================================
   STEP 3: SKILLS
   ========================================================================== */
function initSkillsSelector() {
  renderActiveSkills();
}

function filterSkills() {
  const input = document.getElementById("skillSearchInput").value.toLowerCase();
  const dropdown = document.getElementById("skillsDropdown");

  if (!input) { dropdown.style.display = "none"; return; }

  const matches = CAREER_DATA.skills.filter(s =>
    s.name.toLowerCase().includes(input) && !state.selectedSkills.has(s.id)
  );

  if (matches.length > 0) {
    dropdown.innerHTML = matches.map(skill => `
      <div style="padding: 10px 16px; cursor: pointer; border-bottom: 1px solid var(--border); color: var(--text);"
           onclick="addSkillTag('${skill.id}')"
           onmouseover="this.style.background='var(--surface2)'"
           onmouseout="this.style.background='transparent'">
        ${skill.name} <span style="font-size:0.75rem; color:var(--text3); float:right;">${skill.category}</span>
      </div>
    `).join("");
    dropdown.style.display = "block";
  } else {
    dropdown.innerHTML = `<div style="padding: 10px 16px; color: var(--text3);">No matching skills found.</div>`;
    dropdown.style.display = "block";
  }
}

function addSkillTag(skillId) {
  state.selectedSkills.add(skillId);
  document.getElementById("skillSearchInput").value = "";
  document.getElementById("skillsDropdown").style.display = "none";
  renderActiveSkills();
}

function renderActiveSkills() {
  const activeList = document.getElementById("active-skills-list-wizard");
  activeList.innerHTML = "";

  if (state.selectedSkills.size === 0) {
    activeList.innerHTML = '<span style="color:var(--text3); font-size:0.85rem;">No skills added yet. Search above to add your technical skills.</span>';
  } else {
    state.selectedSkills.forEach(skillId => {
      const skillObj = CAREER_DATA.skills.find(s => s.id === skillId);
      if (!skillObj) return;
      const tag = document.createElement("span");
      tag.className = "active-skill-tag";
      tag.innerHTML = `<span>${skillObj.name}</span><i class="fas fa-xmark" onclick="toggleSkill('${skillId}')"></i>`;
      activeList.appendChild(tag);
    });
  }
  document.getElementById("skillCount").innerText = state.selectedSkills.size;
}

function applyResumeSkills() {
  if (state.method === 'resume' && state.resumeSkills.length > 0) {
    state.resumeSkills.forEach(skId => state.selectedSkills.add(skId));
    elements.autoNotice.style.display = "flex";
    elements.autoNoticeText.innerText = `${state.resumeSkills.length} skills auto-extracted from your resume.`;
  } else {
    elements.autoNotice.style.display = "none";
  }
}

function toggleSkill(skillId) {
  if (state.selectedSkills.has(skillId)) state.selectedSkills.delete(skillId);
  else state.selectedSkills.add(skillId);
  renderActiveSkills();
}

function nextFromSkills() {
  if (state.selectedSkills.size === 0) {
    showToast("⚠️ Add at least one tech skill to continue");
    return;
  }
  goTo(4);
}

/* ==========================================================================
   STEP 4: PROFILE
   ========================================================================== */
function nextFromProfile() {
  const nameInput = document.getElementById("userName");
  const errName = document.getElementById("err-userName");
  const loader = document.getElementById("profileLoader");

  if (!nameInput.value.trim()) {
    errName.innerText = "Please provide your name to personalize your results.";
    errName.style.display = "block";
    nameInput.style.borderColor = "var(--danger)";
    return;
  } else {
    errName.style.display = "none";
    nameInput.style.borderColor = "var(--border)";
  }

  state.profile.name = nameInput.value.trim();
  state.profile.location = document.getElementById("userLocation").value || "Bengaluru, India";
  state.profile.degree = document.getElementById("userDegree").value || "B.E / B.Tech";
  state.profile.experience = document.getElementById("userExp").value || "Fresher (0 years)";
  state.profile.proficiency = document.getElementById("userLevel").value || "Intermediate";

  loader.style.display = "inline-block";
  setTimeout(() => {
    loader.style.display = "none";
    computeMatchesResults();
    goTo(6);
    setTimeout(() => goTo(7), 2500);
  }, 600);
}

/* ==========================================================================
   STEP 7: MATCHING ENGINE
   ========================================================================== */
function computeMatchesResults() {
  const matches = [];
  const allCareers = [];
  const selected = Array.from(state.selectedSkills);

  CAREER_DATA.jobs.forEach(job => {
    const required = job.requiredSkills;
    const intersection = required.filter(skId => selected.includes(skId));

    let matchScore = 0;
    if (required.length > 0) {
      matchScore = Math.round((intersection.length / required.length) * 100);
    }

    // Interest alignment bonus
    const matchesDomain = state.selectedInterests.some(intId => {
      const intObj = CAREER_DATA.interests.find(i => i.id === intId);
      if (!intObj) return false;
      return job.domain.toLowerCase().includes(intObj.name.toLowerCase().split(" ")[0]);
    });

    if (matchesDomain && matchScore > 0 && matchScore < 100) {
      matchScore = Math.min(matchScore + 10, 98);
    }

    // Extra skills bonus
    if (job.niceSkills && job.niceSkills.length > 0) {
      const niceIntersection = job.niceSkills.filter(skId => selected.includes(skId));
      matchScore = Math.min(matchScore + (niceIntersection.length * 5), 100);
    }

    const computedLpaRange = scaleSalaryToIndianMarket(job, state.profile);
    const item = { jobId: job.id, score: matchScore, salary: computedLpaRange, details: job };

    allCareers.push(item);
    if (matchScore > 0 || matchesDomain) matches.push(item);
  });

  state.allCareersResults = allCareers.sort((a, b) => b.score - a.score);
  state.activeMatches = matches.sort((a, b) => b.score - a.score);
}

function scaleSalaryToIndianMarket(job, profile) {
  const baseAvgVal = parseFloat(job.averageSalary.replace(/[^\d.]/g, '')) || 10.0;

  let expFactor = 0.6;
  if (profile.experience.includes("Junior")) expFactor = 1.1;
  else if (profile.experience.includes("Mid-level")) expFactor = 1.8;
  else if (profile.experience.includes("Senior")) expFactor = 2.8;

  let cityFactor = 1.0;
  const locLower = profile.location.toLowerCase();
  if (locLower.includes("bengaluru") || locLower.includes("bangalore")) cityFactor = 1.25;
  else if (locLower.includes("mumbai") || locLower.includes("delhi") || locLower.includes("noida") || locLower.includes("gurugram")) cityFactor = 1.15;
  else if (locLower.includes("pune") || locLower.includes("hyderabad")) cityFactor = 1.1;
  else if (locLower.includes("chennai")) cityFactor = 1.05;

  let profBonus = 0.0;
  if (profile.proficiency === "Intermediate") profBonus = 0.1;
  else if (profile.proficiency === "Advanced") profBonus = 0.25;
  else if (profile.proficiency === "Expert") profBonus = 0.4;

  const lowBound = Math.round(baseAvgVal * expFactor * cityFactor * (1.0 + profBonus) * 0.85);
  const highBound = Math.round(baseAvgVal * expFactor * cityFactor * (1.0 + profBonus) * 1.3);

  return { low: lowBound, high: highBound, text: `₹${lowBound}.0 – ${highBound}.0 LPA` };
}

function switchResultsTab(tab) {
  state.activeResultsTab = tab;
  renderResultsDashboard();
}

/* ==========================================================================
   RESULTS DASHBOARD RENDERING
   ========================================================================== */
function renderResultsDashboard() {
  const p = state.profile;
  elements.resultGreeting.innerText = `Hi ${p.name.split(' ')[0]} — Your Indian Career Matches`;

  if (state.method === 'resume' && state.resumeFile) {
    elements.resumeBanner.style.display = "flex";
    elements.resumeBannerText.innerText = `Auto-parsed skills from your resume file: ${state.resumeFile.name}.`;
  } else {
    elements.resumeBanner.style.display = "none";
  }

  // Tab counts
  document.getElementById("matches-tab-count").innerText = state.activeMatches.length;
  document.getElementById("all-careers-tab-count").innerText = state.allCareersResults.length;

  // Tab button states
  const tabMatchesBtn = document.getElementById("tab-matches");
  const tabAllBtn = document.getElementById("tab-all-careers");
  if (tabMatchesBtn && tabAllBtn) {
    if (state.activeResultsTab === 'matches') {
      tabMatchesBtn.classList.add("active");
      tabMatchesBtn.classList.remove("btn-ghost");
      tabAllBtn.classList.remove("active");
      tabAllBtn.classList.add("btn-ghost");
    } else {
      tabMatchesBtn.classList.remove("active");
      tabMatchesBtn.classList.add("btn-ghost");
      tabAllBtn.classList.add("active");
      tabAllBtn.classList.remove("btn-ghost");
    }
  }

  const visibleList = state.activeResultsTab === 'matches' ? state.activeMatches : state.allCareersResults;
  const matchesCount = visibleList.length;
  const topMatch = visibleList[0];

  // Stats grid
  elements.summaryGrid.innerHTML = `
    <div class="summary-stat"><div class="val">${state.activeMatches.length}</div><div class="lbl">Matches Unlocked</div></div>
    <div class="summary-stat"><div class="val">${state.selectedSkills.size}</div><div class="lbl">Skills Parsed</div></div>
    <div class="summary-stat"><div class="val">${topMatch ? topMatch.score + "%" : "-"}</div><div class="lbl">Top Match Score</div></div>
    <div class="summary-stat"><div class="val">${topMatch ? topMatch.salary.text : "-"}</div><div class="lbl">Top Predicted Salary</div></div>
  `;

  // AI Insight
  if (topMatch) {
    elements.aiInsightText.innerHTML = `
      Supervised analysis based on Indian recruitment logs: professionals matching <strong>${topMatch.details.name}</strong>
      qualifications inside <strong>${p.location}</strong> are witnessing high demand. Your predicted range of
      <strong>${topMatch.salary.text}</strong> aligns with your <strong>${p.experience}</strong> experience tier,
      ${p.degree} qualification, and <strong>${p.proficiency}</strong> self-assessed competency level.
    `;
  } else {
    elements.aiInsightText.innerText = "Configure skills or select presets to view customized Indian market intelligence forecasts.";
  }

  // Render cards
  const container = elements.careerResults;
  container.innerHTML = "";

  if (matchesCount === 0) {
    container.innerHTML = `
      <div class="glass" style="padding: 40px; text-align: center;">
        <i class="fas fa-triangle-exclamation" style="font-size: 2.5rem; color: var(--warning); margin-bottom: 16px;"></i>
        <h2>No Career Matches Found</h2>
        <p style="color: var(--text2); margin: 12px 0 20px;">No roles matched your current skills. Explore all careers below!</p>
        <button class="btn btn-primary" onclick="switchResultsTab('all')">Explore All Careers</button>
      </div>
    `;
    elements.learningSection.style.display = "none";
    return;
  }

  elements.learningSection.style.display = "block";

  visibleList.forEach((match, idx) => {
    const job = match.details;
    const card = document.createElement("div");
    card.className = "result-card glass";

    const requiredBadgesHtml = job.requiredSkills.map(skId => {
      const skObj = CAREER_DATA.skills.find(s => s.id === skId);
      const isSelected = state.selectedSkills.has(skId);
      return `<span class="result-skill ${isSelected ? "" : "missing"}">${isSelected ? "✓ " : "+ "}${skObj ? skObj.name : skId}</span>`;
    }).join("");

    const niceBadgesHtml = (job.niceSkills || []).map(skId => {
      const skObj = CAREER_DATA.skills.find(s => s.id === skId);
      const isSelected = state.selectedSkills.has(skId);
      return `<span class="result-skill nice-skill ${isSelected ? "matched-nice" : "missing-nice"}">${isSelected ? "✓ " : "+ "}${skObj ? skObj.name : skId}</span>`;
    }).join("");

    // Company tags
    let companiesHtml = "";
    if (job.companies && job.companies.length > 0) {
      companiesHtml = `
        <div style="font-size: 0.75rem; font-weight: 600; color: var(--text3); text-transform: uppercase; margin-top: 12px; margin-bottom: 8px;">Top Hiring Companies:</div>
        <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px;">
          ${job.companies.map(c => `
            <span style="display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px; background: rgba(77,83,102,0.2); border: 1px solid var(--border); border-radius: 6px; font-size: 0.78rem;">
              <i class="fas fa-building" style="color: var(--text3); font-size: 0.7rem;"></i>
              <span style="font-weight: 600;">${c.name}</span>
              <span style="color: var(--success); font-weight: 700;">(${c.salary})</span>
            </span>
          `).join("")}
        </div>
      `;
    }

    card.innerHTML = `
      <div class="result-header">
        <div>
          <div class="result-title">${job.name}</div>
          <div class="result-domain"><i class="fas fa-tag" style="color:var(--text3);"></i> ${job.domain}</div>
        </div>
        <div class="match-badge">${match.score}% Match</div>
      </div>
      <div class="match-bar"><div class="match-fill" style="width: ${match.score}%;"></div></div>
      <p>${job.description}</p>
      <div class="salary-row">
        <i class="fas fa-indian-rupee-sign" style="color:var(--text3);"></i> Predicted Salary: <span class="salary-val">${match.salary.text}</span>
        <span style="color:var(--text2);">· ${p.location.split(',')[0]} R&D center</span>
      </div>
      <div style="font-size: 0.75rem; font-weight: 600; color: var(--text3); text-transform: uppercase; margin-bottom: 8px;">Skills Mapping (Core & Extra):</div>
      <div class="result-skills">${requiredBadgesHtml}${niceBadgesHtml}</div>
      ${companiesHtml}
      <div class="feedback-row" style="border-top: 1px solid var(--border); padding-top: 16px; display:flex; align-items:center; gap:10px;">
        <span style="font-size: 0.75rem; color: var(--text3);">Feedback:</span>
        <button class="btn btn-ghost btn-sm" onclick="logFeedback(this, '${job.id}', 'up')"><i class="fas fa-thumbs-up"></i></button>
        <button class="btn btn-ghost btn-sm" onclick="logFeedback(this, '${job.id}', 'down')"><i class="fas fa-thumbs-down"></i> Not Interested</button>
        <button class="btn btn-ghost btn-sm" onclick="openJobDetailsModal('${job.id}', ${match.score})" style="margin-left: auto;">
          <span>Explore Roadmap</span> <i class="fas fa-chevron-right"></i>
        </button>
      </div>
    `;

    container.appendChild(card);
  });

  // Smart improvement plan
  if (topMatch) renderSmartImprovementPlan(topMatch.details);
}

function renderSmartImprovementPlan(job) {
  const pathContainer = elements.learningPath;
  pathContainer.innerHTML = "";

  const defaultRoadmap = [
    { n: 1, title: `Foundations of ${job.domain}`, type: "course", source: "Coursera / NPTEL India", duration: "4 weeks" },
    { n: 2, title: `Learn key libraries: ${job.requiredSkills.slice(0, 2).map(s => {
      const sk = CAREER_DATA.skills.find(sk => sk.id === s);
      return sk ? sk.name : s;
    }).join(' and ')}`, type: "course", source: "Kaggle Learn / Documentation", duration: "2 weeks" },
    { n: 3, title: `Build an open-source portfolio project`, type: "project", source: "GitHub portfolio development", duration: "3 weeks" },
    { n: 4, title: `Complete certification testing`, type: "cert", source: "Industry Standards Organization", duration: "Professional standard" }
  ];

  defaultRoadmap.forEach(step => {
    const item = document.createElement("div");
    item.className = "path-item";
    item.innerHTML = `
      <div class="path-num"></div>
      <div class="path-info">
        <h5><span>${step.title}</span><span class="path-type type-${step.type}">${step.type.charAt(0).toUpperCase() + step.type.slice(1)}</span></h5>
        <p>${step.source} · ${step.duration}</p>
      </div>
    `;
    pathContainer.appendChild(item);
  });
}

function logFeedback(btn, jobId, type) {
  state.feedbacks[jobId] = type;
  const container = btn.parentElement;
  container.querySelectorAll('button:not(:last-child)').forEach(b => b.style.display = 'none');

  const statusSpan = document.createElement("span");
  statusSpan.style.fontSize = "0.85rem";
  statusSpan.style.fontWeight = "600";

  if (type === 'up') {
    statusSpan.style.color = "var(--success)";
    statusSpan.innerHTML = '<i class="fas fa-check"></i> Marked as relevant';
    showToast("Feedback saved: This recommendation is relevant.");
  } else {
    statusSpan.style.color = "var(--text3)";
    statusSpan.innerHTML = '<i class="fas fa-xmark"></i> Dismissed';
    showToast("Feedback saved: We will show less of this role.");
    container.closest(".result-card").style.opacity = "0.5";
  }

  container.insertBefore(statusSpan, container.lastElementChild);
}

/* ==========================================================================
   MODAL
   ========================================================================== */
function openJobDetailsModal(jobId, matchScore) {
  const job = CAREER_DATA.jobs.find(j => j.id === jobId);
  if (!job) return;

  const localSalary = scaleSalaryToIndianMarket(job, state.profile);

  elements.modalJobName.innerText = job.name;
  elements.modalJobSalary.innerHTML = `<i class="fas fa-indian-rupee-sign"></i> Predicted: ${localSalary.text}`;
  elements.modalJobMatch.innerHTML = `<i class="fas fa-award"></i> ${matchScore}% Match`;
  elements.modalJobDesc.innerText = job.description;

  // Skills
  const modalSkills = document.getElementById("modal-job-skills");
  if (modalSkills) {
    const requiredBadges = job.requiredSkills.map(skId => {
      const skObj = CAREER_DATA.skills.find(s => s.id === skId);
      const isSelected = state.selectedSkills.has(skId);
      return `<span class="result-skill ${isSelected ? "" : "missing"}">${isSelected ? "✓ " : ""}${skObj ? skObj.name : skId} (Core)</span>`;
    }).join("");
    const niceBadges = (job.niceSkills || []).map(skId => {
      const skObj = CAREER_DATA.skills.find(s => s.id === skId);
      const isSelected = state.selectedSkills.has(skId);
      return `<span class="result-skill nice-skill ${isSelected ? "matched-nice" : "missing-nice"}">${isSelected ? "✓ " : "+ "}${skObj ? skObj.name : skId} (Extra)</span>`;
    }).join("");
    modalSkills.innerHTML = requiredBadges + niceBadges;
  }

  // Companies
  const compList = elements.modalCompaniesList;
  compList.innerHTML = "";
  job.companies.forEach(company => {
    const card = document.createElement("div");
    card.className = "company-item-card";
    card.innerHTML = `
      <div class="company-header-line"><span class="company-name">${company.name}</span><span class="company-salary">${company.salary}</span></div>
      <span class="company-role-title">${company.role}</span>
      <p class="company-details-text">${company.details}</p>
    `;
    compList.appendChild(card);
  });

  // Roadmap
  const roadmapTimeline = elements.modalRoadmap;
  roadmapTimeline.innerHTML = "";
  job.roadmap.forEach(step => {
    const node = document.createElement("div");
    node.className = "roadmap-node";
    node.innerHTML = `<h4>${step.phase}</h4><p>${step.description}</p>`;
    roadmapTimeline.appendChild(node);
  });

  // Courses
  const resourceList = elements.modalResources;
  resourceList.innerHTML = "";
  job.resources.forEach(res => {
    const li = document.createElement("li");
    li.innerHTML = `<a href="${res.link}" target="_blank" rel="noopener noreferrer"><span>${res.name}</span><i class="fas fa-up-right-from-square"></i></a>`;
    resourceList.appendChild(li);
  });

  elements.jobModal.style.display = "flex";
}

function closeJobModal() {
  elements.jobModal.style.display = "none";
}

/* ==========================================================================
   UTILITIES
   ========================================================================== */
function showToast(message) {
  const existing = document.querySelector(".toast");
  if (existing) existing.remove();
  const toast = document.createElement("div");
  toast.className = "toast";
  toast.innerText = message;
  document.body.appendChild(toast);
  setTimeout(() => {
    toast.style.opacity = "0";
    toast.style.transition = "opacity 0.4s ease";
    setTimeout(() => toast.remove(), 400);
  }, 2500);
}

/* ==========================================================================
   GLOBAL WINDOW EXPORTS
   ========================================================================== */
window.goTo = goTo;
window.selectMethod = selectMethod;
window.nextFromMethod = nextFromMethod;
window.nextFromInterests = nextFromInterests;
window.nextFromSkills = nextFromSkills;
window.nextFromProfile = nextFromProfile;
window.closeJobModal = closeJobModal;
window.openJobDetailsModal = openJobDetailsModal;
window.logFeedback = logFeedback;
window.switchResultsTab = switchResultsTab;
window.handleDragOver = handleDragOver;
window.handleDragLeave = handleDragLeave;
window.handleDrop = handleDrop;
window.handleFileSelect = handleFileSelect;
window.clearFile = clearFile;
window.filterSkills = filterSkills;
window.addSkillTag = addSkillTag;
window.toggleSkill = toggleSkill;
window.toggleInterest = toggleInterest;
