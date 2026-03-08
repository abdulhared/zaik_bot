/* ═══════════════════════════════════════════════════
   ZAIK TRADING HUB — Sidebar Component
═══════════════════════════════════════════════════ */

function renderSidebar(active) {
    const user = getUser();

    const nav = [
        {
            section: 'Main',
            items: [
                { id: 'dashboard',   label: 'Dashboard',   icon: iconBar()   },
                { id: 'journal',     label: 'Journal',     icon: iconBook()  },
                { id: 'analytics',   label: 'Analytics',   icon: iconChart() },
                { id: 'ai-insights', label: 'AI Insights', icon: iconBrain() },
                { id: 'community',   label: 'Community',   icon: iconUsers() },
            ]
        },
        {
            section: 'Account',
            items: [
                { id: 'profile', label: 'Profile', icon: iconUser() },
            ]
        }
    ];

    const navHTML = nav.map(group => `
        <span class="sb-section-lbl">${group.section}</span>
        ${group.items.map(item => {
            const isActive = active === item.id;
            const href = item.id + '.html';
            return `
            <a href="${href}" class="sb-item${isActive ? ' active' : ''}">
                ${item.icon}
                <span>${item.label}</span>
            </a>`;
        }).join('')}
    `).join('');

    const initials = fmt.initials(user?.username || 'T');

    document.getElementById('sidebar-mount').innerHTML = `
    <aside class="sidebar">
        <div class="sb-logo">
            <div class="sb-logo-mark">
                <svg viewBox="0 0 20 20"><polyline points="2,14 7,8 11,11 18,4"/></svg>
            </div>
            <a href="../index.html" class="sb-wordmark">Zaik<span>Hub</span></a>
        </div>

        <nav class="sb-nav">
            ${navHTML}
        </nav>

        <div class="sb-footer">
            <div class="sb-user">
                <div class="sb-avatar">${initials}</div>
                <div class="sb-user-info">
                    <div class="sb-uname">${user?.username || 'Trader'}</div>
                    <div class="sb-uemail">${user?.email || ''}</div>
                </div>
            </div>
            <button class="sb-logout" onclick="doLogout()">
                <svg viewBox="0 0 16 16"><path d="M6 8h8m0 0l-3-3m3 3l-3 3"/><path d="M10 4V3a1 1 0 00-1-1H3a1 1 0 00-1 1v10a1 1 0 001 1h6a1 1 0 001-1v-1"/></svg>
                Logout
            </button>
        </div>
    </aside>`;
}

/* ── Topbar with theme toggle ── */
function renderTopbar() {
    const existing = document.getElementById('topbar-mount');
    if (!existing) return;
    existing.innerHTML = `
    <div class="topbar">
        <button class="theme-toggle" onclick="toggleTheme()" title="Toggle theme">
            <svg class="theme-icon-sun" style="display:none" viewBox="0 0 16 16"><circle cx="8" cy="8" r="3"/><path d="M8 1v2M8 13v2M1 8h2M13 8h2M3.5 3.5l1.4 1.4M11.1 11.1l1.4 1.4M3.5 12.5l1.4-1.4M11.1 4.9l1.4-1.4"/></svg>
            <svg class="theme-icon-moon" viewBox="0 0 16 16"><path d="M13.5 10A6 6 0 016 2.5a6 6 0 100 11 6 6 0 007.5-3.5z"/></svg>
            <span class="theme-toggle-text">Light mode</span>
        </button>
    </div>`;
    // Sync icons with current theme
    const theme = localStorage.getItem('zaik_theme') || 'dark';
    updateThemeIcons(theme);
}

async function doLogout() {
    try { await Auth.logout(); } catch(e) {}
    localStorage.clear();
    window.location.href = '../login.html';
}

/* ── SVG Icons ── */
function iconBar() {
    return `<svg viewBox="0 0 16 16"><rect x="1" y="9" width="4" height="6" rx="1"/><rect x="6" y="5" width="4" height="10" rx="1"/><rect x="11" y="1" width="4" height="14" rx="1"/></svg>`;
}
function iconBook() {
    return `<svg viewBox="0 0 16 16"><path d="M2 2h12v12H2z"/><path d="M5 6h6M5 9h4"/></svg>`;
}
function iconChart() {
    return `<svg viewBox="0 0 16 16"><polyline points="1,12 5,7 9,9 15,3"/></svg>`;
}
function iconBrain() {
    return `<svg viewBox="0 0 16 16"><path d="M6 2.5A3.5 3.5 0 002.5 6c0 1.1.5 2.1 1.3 2.8A2.5 2.5 0 006 13.5h4a2.5 2.5 0 002.2-3.7A3.5 3.5 0 0013.5 6 3.5 3.5 0 0010 2.5"/><path d="M8 2v11"/></svg>`;
}
function iconUsers() {
    return `<svg viewBox="0 0 16 16"><circle cx="5" cy="5" r="2.5"/><path d="M1 13c0-2.2 1.8-4 4-4"/><circle cx="11" cy="5" r="2.5"/><path d="M15 13c0-2.2-1.8-4-4-4"/><path d="M8 10c-2 0-3.5 1.3-3.5 3"/><path d="M11.5 13c0-1.7-1.5-3-3.5-3"/></svg>`;
}
function iconUser() {
    return `<svg viewBox="0 0 16 16"><circle cx="8" cy="5" r="3"/><path d="M2 14c0-3.3 2.7-6 6-6s6 2.7 6 6"/></svg>`;
}
