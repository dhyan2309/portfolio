/**
 * Premium Portfolio Website - Script Engine (Production Version)
 * Patel Ghanshyam Jayeshkumar - Python & AI Developer
 */

document.addEventListener('DOMContentLoaded', () => {
  // Page Loader Fadeout
  const loader = document.getElementById('loader-wrapper');
  if (loader) {
    setTimeout(() => {
      loader.style.opacity = '0';
      setTimeout(() => {
        loader.style.visibility = 'hidden';
      }, 500);
    }, 1200); // Give boot logs time to look professional
  }

  // Core system hooks
  initThemeManager();
  initScrollHandler();
  initTypedEffects();
  setupTerminalConsole();
  setupStatsCounters();
  setupGithubGraph();
  setupSkillCirculars();
  setupProjectHub();
  setupContactForm();
  initAOSResilient();
  initParticlesResilient();
  initChatbotHelper();
  fetchCertificates();
  fetchGithubRepositories();

  // Active user-level telemetry logging
  logPageSession();
});

/**
 * Log page load session details
 */
function logPageSession() {
  // Silent tracking trigger handled by django middleware / log visitor
}

/**
 * Trigger tracking events dynamically (e.g. resume download)
 */
function trackDynamicEvent(eventType, subType) {
  fetch('/api/track-analytics/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      event_type: eventType,
      meta: { resume_type: subType }
    })
  })
  .then(res => res.json())
  .then(data => console.log('Telemetry updated:', data.message))
  .catch(err => console.error('Telemetry fallback active:', err));
}

/**
 * Theme Manager Style Toggle
 */
function initThemeManager() {
  const toggleBtn = document.getElementById('theme-toggle');
  const toggleIcon = toggleBtn?.querySelector('i');
  
  const savedTheme = localStorage.getItem('portfolio-theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
  updateThemeIcon(savedTheme, toggleIcon);

  toggleBtn?.addEventListener('click', () => {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('portfolio-theme', newTheme);
    updateThemeIcon(newTheme, toggleIcon);
    
    if (typeof particlesJS !== 'undefined') {
      initParticlesResilient();
    }
  });
}

function updateThemeIcon(theme, iconEl) {
  if (!iconEl) return;
  iconEl.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
}

/**
 * Custom Scroll & Scroll Progress & Back To Top Tracker
 */
function initScrollHandler() {
  const progressBar = document.querySelector('.scroll-progress');
  const backToTopBtn = document.getElementById('back-to-top');

  window.addEventListener('scroll', () => {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    if (docHeight > 0 && progressBar) {
      const scrollPercent = (scrollTop / docHeight) * 100;
      progressBar.style.width = scrollPercent + '%';
    }

    if (backToTopBtn) {
      if (scrollTop > 500) {
        backToTopBtn.classList.add('visible');
      } else {
        backToTopBtn.classList.remove('visible');
      }
    }
  });

  backToTopBtn?.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

function smoothScroll(targetSelector) {
  const target = document.querySelector(targetSelector);
  if (target) {
    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

/**
 * Typing Animations using Typed.js
 */
function initTypedEffects() {
  if (typeof Typed !== 'undefined') {
    new Typed('#typed-element', {
      strings: [
        'Python Development',
        'Django Web Architecture',
        'AI Automation Workflows',
        'LangChain & Vector RAG Databases',
        'Data Engineering Pipelines'
      ],
      typeSpeed: 50,
      backSpeed: 30,
      backDelay: 1800,
      loop: true,
      cursorChar: '|'
    });
  }
}

/**
 * Resilient Particles background configurations
 */
function initParticlesResilient() {
  if (typeof particlesJS !== 'undefined') {
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    const pColor = isDark ? '#ffffff' : '#2563eb';
    const lColor = isDark ? '#3b82f6' : '#2563eb';
    particlesJS('particles-js', {
      "particles": {
        "number": { "value": 65, "density": { "enable": true, "value_area": 800 } },
        "color": { "value": pColor },
        "shape": { "type": "circle" },
        "opacity": { "value": isDark ? 0.12 : 0.05, "random": false },
        "size": { "value": 3, "random": true },
        "line_linked": { "enable": true, "distance": 150, "color": lColor, "opacity": isDark ? 0.08 : 0.02, "width": 1 },
        "move": { "enable": true, "speed": 1.2, "direction": "none", "random": false, "straight": false, "out_mode": "out", "bounce": false }
      },
      "interactivity": { "detect_on": "canvas", "events": { "onhover": { "enable": true, "mode": "grab" }, "resize": true } },
      "retina_detect": true
    });
  }
}

function initAOSResilient() {
  if (typeof AOS !== 'undefined') {
    AOS.init({ duration: 800, easing: 'ease-in-out', once: true });
  }
}

/**
 * Showcase Terminal bootlogs simulator
 */
function setupTerminalConsole() {
  const bootLogs = [
    { text: "Initializing local developer profile...", delay: 200, type: "comment" },
    { text: "Connecting database engines; loaded SQLite local instance...", delay: 500, type: "comment" },
    { text: "Verifying active components: 12 key project packages linked.", delay: 800, type: "success" },
    { text: "Initializing AI endpoints... chat assist Gemini mode ON.", delay: 1100, type: "success" },
    { text: "system.status()", delay: 1400, type: "input" },
    { text: "'Active & open for python developer & AI engineering tasks!'", delay: 1800, type: "success" }
  ];

  const terminalBody = document.getElementById('terminal-interactive-body');
  if (!terminalBody) return;

  bootLogs.forEach((log) => {
    setTimeout(() => {
      const p = document.createElement('p');
      p.className = 'terminal-line';
      if (log.type === 'comment') {
        p.innerHTML = `<span class="text-muted"># ${log.text}</span>`;
      } else if (log.type === 'success') {
        p.innerHTML = `<span class="terminal-green-text">✔ ${log.text}</span>`;
      } else if (log.type === 'input') {
        p.innerHTML = `<span class="terminal-blue-text">$&gt; ${log.text}</span>`;
      } else {
        p.textContent = log.text;
      }
      terminalBody.appendChild(p);
      terminalBody.scrollTop = terminalBody.scrollHeight;
    }, log.delay);
  });
}

/**
 * Animated statistics numbers (Intersection observer based)
 */
function setupStatsCounters() {
  const statsElements = document.querySelectorAll('.counter-val');
  if (statsElements.length === 0) return;

  const animateCounter = (el) => {
    const target = parseFloat(el.getAttribute('data-target'));
    const duration = 2000;
    const start = 0;
    const stepTime = 30;
    const steps = duration / stepTime;
    const increment = target / steps;
    let current = start;

    const timer = setInterval(() => {
      current += increment;
      if (current >= target) {
        clearInterval(timer);
        el.textContent = target + "+";
      } else {
        el.textContent = Math.floor(current) + "+";
      }
    }, stepTime);
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        animateCounter(entry.target);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.5 });

  statsElements.forEach(el => observer.observe(el));
}

/**
 * Generate contributions boxes for GitHub chart simulation
 */
function setupGithubGraph() {
  const grid = document.getElementById('github-contributions-grid');
  if (!grid) return;
  const days = 196; // Columns and grid alignment helper
  for (let i = 0; i < days; i++) {
    const cube = document.createElement('span');
    const level = Math.floor(Math.random() * 5);
    cube.className = `github-cube lvl-${level}`;
    grid.appendChild(cube);
  }
}

/**
 * Circular progress bars loading logic
 */
function setupSkillCirculars() {
  const circles = document.querySelectorAll('.circular-progress-wrapper');
  if (circles.length === 0) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const targetPercent = parseInt(el.getAttribute('data-percentage') || '0');
        const progressBar = el.querySelector('.circular-bar');
        const textVal = el.querySelector('.circular-percentage-val');
        
        // Calculate offset (SVG circle radius = 40, circum = 251.2)
        const radius = 40;
        const circumference = 2 * Math.PI * radius;
        const offset = circumference - (targetPercent / 100) * circumference;

        if (progressBar) {
          progressBar.style.strokeDasharray = circumference;
          progressBar.style.strokeDashoffset = offset;
        }

        // Animate count text
        let count = 0;
        const interval = setInterval(() => {
          if (count >= targetPercent) {
            clearInterval(interval);
            if (textVal) textVal.textContent = targetPercent + "%";
          } else {
            count++;
            if (textVal) textVal.textContent = count + "%";
          }
        }, 15);

        observer.unobserve(el);
      }
    });
  }, { threshold: 0.2 });

  circles.forEach(c => observer.observe(c));
}

const LOCAL_PROJECTS = [
  {
    slug_name: "dreamland-travels",
    title: "Dreamland Travels System",
    description: "Full-stack tourism portal with integrated booking calendars, automatic invoice generation (PDF downloads), custom admin management panel, and emails validation.",
    technologies: ["Django", "PostgreSQL", "Bootstrap 5", "ReportLab", "SMTP API"],
    features: [
      "Automatic PDF Invoice Generation",
      "Interactive Booking Calendar",
      "User Auth & Profile management",
      "Custom validation checks",
      "Visual Admin Dashboard"
    ],
    challenges: "Generating dynamic PDF tables with ReportLab dynamically while keeping server memory usage low during high traffic.",
    solutions: "Implemented buffer-streamed writing so PDFs are generated on-the-fly and written directly to response streams without local disk overhead.",
    thumbnail: "https://images.unsplash.com/photo-1488646953014-85cb44e25828?q=80&w=600",
    demo_link: "https://dreamlandtravels.dhyan.dev",
    github_link: "https://github.com/dhyan2309/dreamland",
    views_count: 142
  },
  {
    slug_name: "ai-automation-workflow",
    title: "AI Automation Workflow",
    description: "Intelligent processing engine parsing customer inquiries. Uses OpenAI/Gemini models, semantic analysis, and LangChain memory structures for autonomous response dispatch.",
    technologies: ["Python", "OpenAI GPT-4o", "Gemini API", "LangChain", "Chroma DB"],
    features: [
      "Semantic Text Classification",
      "LangChain memory stores",
      "Multi-Model LLM routing fallback",
      "ChromaDB Vector Store RAG pipeline",
      "Background scheduling tasks"
    ],
    challenges: "High latency when chaining multiple generative model prompts together sequentially, leading to HTTP timeouts on client requests.",
    solutions: "Refactored sequence pipes into asynchronous coroutines, feeding chunk streams directly back to client web sockets.",
    thumbnail: "assets/images/ai-workflow.png",
    demo_link: "https://ai-workflow.dhyan.dev",
    github_link: "https://github.com/dhyan2309",
    views_count: 98
  },
  {
    slug_name: "api-integration-hub",
    title: "API Integration Hub",
    description: "Unified middleware webhook listener synchronizing payloads between Stripe, GitHub commits, and business messaging triggers via scalable backend endpoints.",
    technologies: ["Flask", "Celery", "Redis", "Stripe API", "GitHub Webhooks"],
    features: [
      "Secure Signature Verification",
      "Celery background retry mechanisms",
      "Live console logger",
      "Multi-channel outputs dispatch (Slack, Discord)"
    ],
    challenges: "Handling out-of-order webhook delivery from different vendors (like Stripe and GitHub) when updating sequential database states.",
    solutions: "Utilized Redis distributed locking together with message timestamps to guard entry increments.",
    thumbnail: "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?q=80&w=600",
    demo_link: "https://api-hub.dhyan.dev",
    github_link: "https://github.com/dhyan2309/task-3-Third-Party-API-Integration-REST-APIWebhook-",
    views_count: 84
  },
  {
    slug_name: "analytics-dashboard",
    title: "Smart Analytics Dashboard",
    description: "A high-fidelity administrative console visualization framework rendering real-time business health indices, server log parsing outputs, and user behaviors.",
    technologies: ["Django", "SQLite", "Chart.js", "HTML5/CSS3", "JavaScript ES6"],
    features: [
      "Real-time activity feeds",
      "Responsive multi-chart canvas grids",
      "Secure user session track filters",
      "Advanced date queries range inputs"
    ],
    challenges: "Aggregating millions of tracking logs in raw SQLite database causing page loads to stall for seconds.",
    solutions: "Added database indexing on timestamp columns and built hourly background aggregate models, accelerating query speeds by 200x.",
    thumbnail: "https://images.unsplash.com/photo-1460925895917-afdab827c52f?q=80&w=600",
    demo_link: "https://analytics.dhyan.dev",
    github_link: "https://github.com/dhyan2309/task-2-Custom-Dashboard",
    views_count: 176
  },
  {
    slug_name: "gym-management",
    title: "Gym Management System",
    description: "Database dashboard managing member profiles, enrollment plans, daily schedules, monthly payouts trackers, and trainer assignments schemas.",
    technologies: ["Django", "MySQL", "Bootstrap 5 UI", "AJForms"],
    features: [
      "Member attendance tracking",
      "Auto renew status warnings alerts",
      "Relational schemas trainers & rooms",
      "Invoice downloads & pdf printer"
    ],
    challenges: "Complex membership expiry logic requiring daily cron checks to update status entries in MySQL database.",
    solutions: "Wrote a custom Django management task and set up a Celery periodic chore to scan and alert ex-members automatically each morning.",
    thumbnail: "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?q=80&w=600",
    demo_link: "https://gym.dhyan.dev",
    github_link: "https://github.com/dhyan2309",
    views_count: 53
  },
  {
    slug_name: "restaurant-placing-engine",
    title: "Restaurant Placing Engine",
    description: "Real-time table-side order processing framework mapping chef dashboards, kitchen queue alerts, and billing receipts layouts.",
    technologies: ["Django Channels", "SQLite", "WebSockets", "HTML5", "CSS3"],
    features: [
      "Instant orders dispatching",
      "Chef dashboard ticket actions",
      "Customer order follow-ups progress bar",
      "Split-billing layout calc calculator"
    ],
    challenges: "Keeping active kitchen dashboard state synchronized across multiple terminal touchpads without page refreshes.",
    solutions: "Implemented Django Channels WebSockets groups, broadcasting json packets instantly on order status updates.",
    thumbnail: "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?q=80&w=600",
    demo_link: "https://restaurant.dhyan.dev",
    github_link: "https://github.com/dhyan2309",
    views_count: 71
  }
];

/**
 * Project grid fetch API & details modals
 */
function setupProjectHub() {
  const grid = document.getElementById('projects-target-grid');
  if (!grid) return;

  const renderProjects = (projs) => {
    grid.innerHTML = ''; // Clear default mock placeholders
    projs.forEach(p => {
      let badgeString = p.technologies.slice(0, 3).map(tech => `<span class="project-tag">${tech}</span>`).join('');
      
      // Determine ecosystem category class based on tags
      const techLower = p.technologies.map(t => t.toLowerCase()).join(' ');
      let category = 'django';
      if (techLower.includes('gemini') || techLower.includes('openai') || techLower.includes('langchain') || techLower.includes('llm') || techLower.includes('chromadb')) {
        category = 'ai';
      } else if (techLower.includes('rest') || techLower.includes('chart') || techLower.includes('telemetry') || techLower.includes('webhook') || techLower.includes('stripe') || techLower.includes('flask')) {
        category = 'dashboard';
      }

      const cardHTML = `
        <div class="col-md-6 col-lg-4 project-item" data-category="${category}" style="animation: fadeInUp 0.4s ease;">
          <div class="project-card glass-card p-3 h-100 d-flex flex-column" onclick="launchProjectSpecs('${p.slug_name}')">
            <div class="project-img-wrapper mb-3 position-relative overflow-hidden rounded-3">
              <img src="${p.thumbnail || 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?q=80&w=400'}" alt="${p.title}" class="project-img">
              <div class="project-hover-overlay d-flex align-items-center justify-content-center">
                <span class="btn btn-sm btn-primary rounded-pill px-3 py-2"><i class="fas fa-search-plus me-2"></i>Inspect Architecture</span>
              </div>
            </div>
            <div class="d-flex flex-wrap gap-1 mb-2">${badgeString}</div>
            <h4 class="project-title fw-bold mb-2">${p.title}</h4>
            <p class="project-desc text-secondary small mb-4">${p.description}</p>
            <div class="mt-auto pt-3 border-top border-secondary d-flex justify-content-between align-items-center">
              <span class="text-primary small fw-bold">View Technical Specs <i class="fas fa-arrow-right ms-1"></i></span>
              <small class="text-muted"><i class="far fa-eye me-1"></i>${p.views_count} hits</small>
            </div>
          </div>
        </div>
      `;
      grid.insertAdjacentHTML('beforeend', cardHTML);
    });

    initGridFilters();
  };

  // Fetch projects list from Django database details API
  fetch('/api/projects/')
    .then(res => res.json())
    .then(resData => {
      if (resData.status === 'success') {
        renderProjects(resData.data);
      } else {
        throw new Error("Invalid API response format");
      }
    })
    .catch(err => {
      console.warn("Could not fetch portfolio database items, applying local seeds:", err);
      renderProjects(LOCAL_PROJECTS);
    });
}

function initGridFilters() {
  const filterButtons = document.querySelectorAll('.filter-btn');
  const searchInput = document.getElementById('project-search');

  const runFilters = () => {
    const activeCategory = document.querySelector('.filter-btn.active')?.getAttribute('data-filter') || 'all';
    const searchQuery = searchInput?.value.toLowerCase().trim() || '';
    const items = document.querySelectorAll('.project-item');

    items.forEach(item => {
      const category = item.getAttribute('data-category');
      const title = item.querySelector('.project-title')?.textContent.toLowerCase() || '';
      const desc = item.querySelector('.project-desc')?.textContent.toLowerCase() || '';

      const matchesCategory = activeCategory === 'all' || category === activeCategory;
      const matchesSearch = title.includes(searchQuery) || desc.includes(searchQuery);

      if (matchesCategory && matchesSearch) {
        item.style.display = 'block';
        item.style.opacity = '1';
      } else {
        item.style.display = 'none';
        item.style.opacity = '0';
      }
    });
  };

  filterButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      filterButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      runFilters();
    });
  });

  searchInput?.addEventListener('input', runFilters);
}

/**
 * Launch Technical details popup modal from Django database API
 */
function launchProjectSpecs(slug) {
  const modal = new bootstrap.Modal(document.getElementById('projectDetailModal'));
  const bodyEl = document.getElementById('projectDetailModalBody');
  const titleEl = document.getElementById('projectDetailModalLabel');

  bodyEl.innerHTML = `
    <div class="text-center py-5">
      <span class="spinner-border text-primary" role="status"></span>
      <p class="mt-2 text-muted">Routing specs model from Django API...</p>
    </div>
  `;
  modal.show();

  const populateModal = (item) => {
    titleEl.textContent = item.title;
    
    let featureList = item.features.map(f => `<li><i class="fas fa-check text-success me-2"></i>${f}</li>`).join('');
    let techBadge = item.technologies.map(t => `<span class="badge bg-primary rounded-pill me-1 px-3 py-1 mb-1">${t}</span>`).join('');

    const specHTML = `
      <div class="row g-4">
        <div class="col-md-5">
          <img src="${item.thumbnail || 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?q=80&w=400'}" alt="${item.title}" class="img-fluid rounded-3 border">
          
          <div class="mt-4">
            <h6 class="fw-bold text-gradient-primary">Tech Stack Configuration:</h6>
            <div class="d-flex flex-wrap mt-2">${techBadge}</div>
          </div>

          <div class="mt-4 d-grid gap-2">
            <a href="${item.github_link}" target="_blank" class="btn btn-outline-secondary btn-sm"><i class="fab fa-github me-2"></i>Examine Source Code</a>
            <a href="${item.demo_link}" target="_blank" class="btn btn-primary btn-sm"><i class="fas fa-external-link-alt me-2"></i>Explore Live Endpoint</a>
          </div>
        </div>
        <div class="col-md-7">
          <h5 class="fw-bold mb-2">Project Features:</h5>
          <ul class="list-unstyled mb-4">${featureList}</ul>

          <h6 class="fw-bold text-warning mb-1"><i class="fas fa-exclamation-triangle me-2"></i>Key Engineering Challenges:</h6>
          <p class="text-secondary small mb-3">${item.challenges}</p>

          <h6 class="fw-bold text-success mb-1"><i class="fas fa-lightbulb me-2"></i>Solution Design:</h6>
          <p class="text-secondary small">${item.solutions}</p>
        </div>
      </div>
    `;
    bodyEl.innerHTML = specHTML;
  };

  fetch(`/api/projects/?slug=${slug}`)
    .then(res => res.json())
    .then(resData => {
      if (resData.status === 'success') {
        populateModal(resData.data);
      } else {
        throw new Error("Invalid spec response");
      }
    })
    .catch(err => {
      console.warn("Failed to fetch design specifications from API, falling back to local seed:", err);
      const localItem = LOCAL_PROJECTS.find(p => p.slug_name === slug);
      if (localItem) {
        populateModal(localItem);
      } else {
        bodyEl.innerHTML = `<div class="alert alert-danger text-center">Failed to fetch design specifications.</div>`;
      }
    });
}

/**
 * Dynamic GitHub Repos dynamic fetch
 */
function fetchGithubRepositories() {
  const target = document.getElementById('github-repos-grid');
  if (!target) return;

  fetch('/api/github-repos/')
    .then(res => res.json())
    .then(resData => {
      if (resData.status === 'success') {
        target.innerHTML = ''; // clear mock content
        const repos = resData.data.slice(0, 3); // top 3 updated

        repos.forEach(repo => {
          let langs = repo.languages.map(l => `<span class="badge bg-secondary-dim border text-secondary small rounded-pill px-2 py-1">${l}</span>`).join(' ');
          const cardHTML = `
            <div class="col-12" style="animation: fadeInUp 0.4s ease;">
              <a href="${repo.url}" target="_blank" class="text-decoration-none">
                <div class="github-repo-card glass-card p-3">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <h6 class="fw-bold text-white mb-0"><i class="fab fa-git-alt text-primary me-2"></i>${repo.name}</h6>
                    <span class="small text-muted"><i class="far fa-star text-warning me-1"></i>${repo.stars} stars</span>
                  </div>
                  <p class="text-secondary mb-3 small">${repo.description}</p>
                  <div class="d-flex justify-content-between align-items-center">
                    <div class="d-flex gap-1">${langs}</div>
                    <small class="text-muted" style="font-size:0.75rem;">Updated ${repo.updated_at}</small>
                  </div>
                </div>
              </a>
            </div>
          `;
          target.insertAdjacentHTML('beforeend', cardHTML);
        });
      }
    })
    .catch(err => console.error("GitHub fetch fallback active:", err));
}

/**
 * Dynamic Certifications load
 */
function fetchCertificates() {
  const target = document.getElementById('certificates-target-grid');
  if (!target) return;

  fetch('/api/certificates/')
    .then(res => res.json())
    .then(resData => {
      if (resData.status === 'success') {
        const certs = resData.data.slice(0, 3); // top 3
        target.innerHTML = '';

        certs.forEach((c, idx) => {
          let icons = c.issuer.toLowerCase().includes('ibm') ? 'fab fa-ibm text-primary' : 'fas fa-graduation-cap text-info';
          const cardHTML = `
            <div class="col-md-6 col-lg-4" style="animation: fadeInUp 0.4s ease; animation-delay: ${idx * 100}ms">
              <div class="cert-card glass-card p-3">
                <div class="cert-icon"><i class="${icons}"></i></div>
                <div class="cert-meta">
                  <h6 class="cert-title mb-1 text-white">${c.title}</h6>
                  <p class="cert-issuer mb-2 small text-secondary">${c.issuer} &bull; ${c.category}</p>
                  <a href="${c.verification_link}" target="_blank" class="small text-primary text-decoration-none">Verify Credential <i class="fas fa-external-link-alt ms-1" style="font-size:0.7rem;"></i></a>
                </div>
              </div>
            </div>
          `;
          target.insertAdjacentHTML('beforeend', cardHTML);
        });
      }
    });
}

/**
 * Handle Contact messaging submit
 */
function setupContactForm() {
  const form = document.getElementById('portfolioContactForm');
  const alertContainer = document.getElementById('form-alert-container');

  form?.addEventListener('submit', (e) => {
    e.preventDefault();
    
    const name = document.getElementById('contactName')?.value.trim();
    const email = document.getElementById('contactEmail')?.value.trim();
    const subject = document.getElementById('contactSubject')?.value.trim();
    const message = document.getElementById('contactMessage')?.value.trim();
    const captchaChecked = document.getElementById('captchaSimulate')?.checked;

    if (!captchaChecked) {
      showSubmissionToast("danger", "Flag Error: Please verify you are not a robot.");
      return;
    }

    if (!name || !email || !subject || !message) {
      showSubmissionToast("danger", "Failed to submit: All form fields are required.");
      return;
    }

    const submitBtn = document.getElementById('contact-btn-submit');
    const origHTML = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = `<span class="spinner-border spinner-border-sm" role="status"></span> Submitting...`;

    fetch('/api/contact/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
      },
      body: JSON.stringify({
        name: name,
        email: email,
        subject: subject,
        message: message,
        recaptcha_token: 'mock_captcha_token'
      })
    })
    .then(res => {
      submitBtn.disabled = false;
      submitBtn.innerHTML = origHTML;
      if (!res.ok) {
        throw new Error("Form dispatch rejected.");
      }
      return res.json();
    })
    .then(data => {
      showSubmissionToast("success", `<strong>Success:</strong> ${data.message}`);
      form.reset();
    })
    .catch(err => {
      console.error(err);
      showSubmissionToast("danger", "Could not dispatch messaging. Check internet connections.");
    });
  });

  function showSubmissionToast(type, msg) {
    if (!alertContainer) return;
    alertContainer.innerHTML = `
      <div class="alert alert-${type} alert-dismissible fade show glass-card mt-3" style="border-radius:12px;">
        ${msg}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
      </div>
    `;
  }
}

/**
 * Floating AI Assistant Chatbot
 */
function initChatbotHelper() {
  const chatbotToggle = document.getElementById('chatbot-toggle');
  const chatbotClose = document.getElementById('chatbot-close');
  const chatbotContainer = document.getElementById('chatbot-container');
  const chatbotForm = document.getElementById('chatbotForm');
  const messagesBox = document.getElementById('chatbot-messages-box');
  const chatbotInput = document.getElementById('chatbotInput');

  chatbotToggle?.addEventListener('click', () => {
    chatbotContainer.classList.toggle('active');
    
    // Hide unread badge notification
    const badge = chatbotToggle.querySelector('.badge');
    if (badge) badge.style.display = 'none';

    // Auto focus input
    if (chatbotContainer.classList.contains('active')) {
      chatbotInput.focus();
    }
  });

  chatbotClose?.addEventListener('click', () => {
    chatbotContainer.classList.remove('active');
  });

  chatbotForm?.addEventListener('submit', (e) => {
    e.preventDefault();
    const messageText = chatbotInput.value.trim();
    if (!messageText) return;

    appendChatMessage(messageText, 'user-msg');
    chatbotInput.value = '';

    // Typing simulated block
    const typingIndicator = appendTypingIndicator();

    fetch('/api/chatbot/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message: messageText })
    })
    .then(res => res.json())
    .then(data => {
      typingIndicator.remove();
      if (data.status === 'success') {
        appendChatMessage(data.reply, 'system-msg');
      } else {
        appendChatMessage("Sorry, my connection is unstable. Please check back shortly.", 'system-msg');
      }
    })
    .catch(err => {
      typingIndicator.remove();
      appendChatMessage("Connection timed out. Ask me about Patel Ghanshyam!", 'system-msg');
    });
  });
}

function appendChatMessage(text, styleClass) {
  const msgBox = document.getElementById('chatbot-messages-box');
  if (!msgBox) return;

  const div = document.createElement('div');
  div.className = `chat-msg ${styleClass}`;
  div.innerHTML = text; // allow markup in replies e.g. emails link, resume link
  msgBox.appendChild(div);
  msgBox.scrollTop = msgBox.scrollHeight;
  return div;
}

function appendTypingIndicator() {
  const msgBox = document.getElementById('chatbot-messages-box');
  if (!msgBox) return;

  const div = document.createElement('div');
  div.className = 'chat-msg system-msg chat-msg-typing';
  div.innerHTML = `
    <span class="typing-dot"></span>
    <span class="typing-dot"></span>
    <span class="typing-dot"></span>
  `;
  msgBox.appendChild(div);
  msgBox.scrollTop = msgBox.scrollHeight;
  return div;
}

function sendQuickPrompt(promptText) {
  const chatbotInput = document.getElementById('chatbotInput');
  const chatbotForm = document.getElementById('chatbotForm');
  if (chatbotInput) {
    chatbotInput.value = promptText;
    const event = new Event('submit');
    chatbotForm.dispatchEvent(event);
  }
}
