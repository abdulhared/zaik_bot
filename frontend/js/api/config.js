/* ═══════════════════════════════════════════════════
   ZAIK TRADING HUB — API Config & Helpers
   All backend endpoints preserved exactly.
═══════════════════════════════════════════════════ */

const API_BASE = 'http://127.0.0.1:5000';

const getToken = () => localStorage.getItem('zaik_token');
const getUser  = () => JSON.parse(localStorage.getItem('zaik_user') || 'null');

async function api(endpoint, method = 'GET', body = null) {
    const headers = { 'Content-Type': 'application/json' };
    const token = getToken();
    if (token) headers['Authorization'] = `Bearer ${token}`;

    const opts = { method, headers };
    if (body) opts.body = JSON.stringify(body);

    const res = await fetch(`${API_BASE}${endpoint}`, opts);

    if (res.status === 401) {
        localStorage.clear();
        window.location.href = getBasePath() + 'login.html';
        return;
    }
    return res.json();
}

function getBasePath() {
    return window.location.pathname.includes('/pages/') ? '../' : '';
}

/* ── Auth — POST /api/auth/register | /api/auth/login | /api/auth/logout  GET /api/auth/me */
const Auth = {
    register: (d) => api('/api/auth/register', 'POST', d),
    login:    (d) => api('/api/auth/login',    'POST', d),
    logout:   ()  => api('/api/auth/logout',   'POST'),
    me:       ()  => api('/api/auth/me',        'GET'),
};

/* ── Trades — GET/POST /api/trades/  GET/PUT/DELETE /api/trades/<id> */
const Trades = {
    getAll:  ()        => api('/api/trades/',       'GET'),
    getOne:  (id)      => api(`/api/trades/${id}`,  'GET'),
    create:  (d)       => api('/api/trades/',        'POST', d),
    update:  (id, d)   => api(`/api/trades/${id}`,  'PUT',  d),
    delete:  (id)      => api(`/api/trades/${id}`,  'DELETE'),
};

/* ── Analytics — GET /api/analytics/* */
const Analytics = {
    summary:     () => api('/api/analytics/summary',      'GET'),
    equityCurve: () => api('/api/analytics/equity-curve', 'GET'),
    bySession:   () => api('/api/analytics/by-session',   'GET'),
    byAsset:     () => api('/api/analytics/by-asset',     'GET'),
    calendar:    () => api('/api/analytics/calendar',     'GET'),
};

/* ── AI — POST /api/ai/analyse */
const AI = {
    analyse: () => api('/api/ai/analyse', 'POST'),
};

/* ── Export — GET /api/export/csv | /api/export/pdf */
const Export = {
    _download: async (endpoint, filename) => {
        const res = await fetch(`${API_BASE}${endpoint}`, {
            headers: { 'Authorization': `Bearer ${getToken()}` }
        });
        if (!res.ok) { showToast('Export not available yet', 'error'); return; }
        const blob = await res.blob();
        const url  = URL.createObjectURL(blob);
        const a    = Object.assign(document.createElement('a'), { href: url, download: filename });
        document.body.appendChild(a); a.click();
        document.body.removeChild(a); URL.revokeObjectURL(url);
    },
    csv: () => Export._download('/api/export/csv', `zaik_trades_${today()}.csv`),
    pdf: () => Export._download('/api/export/pdf', `zaik_trades_${today()}.pdf`),
};

/* ── Helpers ── */
const today = () => new Date().toISOString().slice(0, 10);

const fmt = {
    date: (s) => {
        if (!s) return '—';
        return new Date(s).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' });
    },
    dateTime: (s) => {
        if (!s) return '—';
        return new Date(s).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', hour: '2-digit', minute: '2-digit' });
    },
    currency: (v) => {
        if (v === null || v === undefined) return '—';
        const n = parseFloat(v);
        return (n >= 0 ? '+$' : '-$') + Math.abs(n).toFixed(2);
    },
    pnlClass:    (v) => parseFloat(v) >= 0 ? 'cell-pos' : 'cell-neg',
    badgeDir:    (d) => d === 'buy' ? 'badge-buy' : 'badge-sell',
    badgeResult: (r) => ({ win: 'badge-win', loss: 'badge-loss', breakeven: 'badge-be' }[r] || 'badge-be'),
    initials:    (name) => (name || 'U').split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2),
};

/* ── Toast ── */
function showToast(msg, type = 'info') {
    const t = document.createElement('div');
    t.className = `toast ${type}`;
    t.innerHTML = `<svg viewBox="0 0 16 16" fill="none" style="width:15px;height:15px;flex-shrink:0;" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="8" cy="8" r="6"/><path d="M8 5v3M8 11h.01"/></svg>${msg}`;
    document.body.appendChild(t);
    setTimeout(() => { t.style.opacity = '0'; t.style.transition = 'opacity 0.3s'; setTimeout(() => t.remove(), 350); }, 3000);
}

/* ── Theme ── */
function initTheme() {
    const saved = localStorage.getItem('zaik_theme') || 'dark';
    applyTheme(saved);
}

function applyTheme(theme) {
    if (theme === 'light') {
        document.documentElement.classList.add('light');
    } else {
        document.documentElement.classList.remove('light');
    }
    localStorage.setItem('zaik_theme', theme);
    updateThemeIcons(theme);
}

function toggleTheme() {
    const current = localStorage.getItem('zaik_theme') || 'dark';
    const next    = current === 'dark' ? 'light' : 'dark';
    // Add transition class so CSS animates smoothly on manual toggle only
    document.documentElement.classList.add('theme-transitioning');
    applyTheme(next);
    // Remove after transition completes so page loads don't animate
    setTimeout(() => document.documentElement.classList.remove('theme-transitioning'), 400);
}

function updateThemeIcons(theme) {
    document.querySelectorAll('.theme-toggle-text').forEach(el => {
        el.textContent = theme === 'dark' ? 'Light mode' : 'Dark mode';
    });
    document.querySelectorAll('.theme-icon-sun').forEach(el => {
        el.style.display = theme === 'dark' ? 'block' : 'none';
    });
    document.querySelectorAll('.theme-icon-moon').forEach(el => {
        el.style.display = theme === 'dark' ? 'none' : 'block';
    });
}

/* ── Auth Guards ── */
const requireAuth  = () => { if (!getToken()) window.location.href = getBasePath() + 'login.html'; };
const requireGuest = () => { if (getToken())  window.location.href = getBasePath() + 'pages/dashboard.html'; };

/* ── Theme is now applied via blocking inline script in <head> of each page.
      initTheme() here only syncs the toggle button icons after DOM is ready. ── */
document.addEventListener('DOMContentLoaded', () => {
    const saved = localStorage.getItem('zaik_theme') || 'dark';
    updateThemeIcons(saved);
});
