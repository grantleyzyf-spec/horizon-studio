const STORAGE_KEY = "horizon_studio_gh_v1";
const API_ROOT = "../api";

const state = {
  index: null,
  currentDigest: null,
  runs: null,
  real200: null,
  gh: loadGhSettings(),
  configObj: null,
  configSha: null,
  rawMode: false,
  profileSha: null,
};

function loadGhSettings() {
  try {
    const parsed = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    return {
      repo: parsed.repo || "",
      branch: parsed.branch || "main",
      configPath: parsed.configPath || "data/config.github.json",
      token: parsed.token || "",
    };
  } catch {
    return { repo: "", branch: "main", configPath: "data/config.github.json", token: "" };
  }
}

function saveGhSettings(settings) {
  state.gh = settings;
  localStorage.setItem(STORAGE_KEY, JSON.stringify(settings));
  renderGhPill();
}

function showToast(message, isError = false) {
  const el = document.getElementById("toast");
  el.textContent = message;
  el.style.borderColor = isError ? "var(--red)" : "var(--accent)";
  el.classList.remove("hidden");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => el.classList.add("hidden"), 3500);
}

function safeHref(url) {
  try {
    const u = new URL(url);
    if (u.protocol === "http:" || u.protocol === "https:") return u.toString();
  } catch {
    // ignore invalid URL
  }
  return "#";
}

function el(tag, attrs = {}, children = []) {
  const node = document.createElement(tag);
  for (const [key, val] of Object.entries(attrs)) {
    if (key === "class") node.className = val;
    else if (key === "text") node.textContent = val;
    else if (key.startsWith("on") && typeof val === "function") node.addEventListener(key.slice(2), val);
    else if (val !== undefined && val !== null) node.setAttribute(key, String(val));
  }
  for (const child of children) {
    if (child == null) continue;
    node.append(typeof child === "string" ? document.createTextNode(child) : child);
  }
  return node;
}

function utf8ToBase64(str) {
  const bytes = new TextEncoder().encode(str);
  let binary = "";
  for (const b of bytes) binary += String.fromCharCode(b);
  return btoa(binary);
}

function base64ToUtf8(b64) {
  const binary = atob(b64.replace(/\n/g, ""));
  const bytes = Uint8Array.from(binary, (c) => c.charCodeAt(0));
  return new TextDecoder().decode(bytes);
}

async function ghRequestRepo(repo, path, options = {}) {
  const { token } = state.gh;
  if (!repo || !token) {
    throw new Error("请先点击右上角“连接 GitHub”配置仓库与 PAT");
  }
  const resp = await fetch(`https://api.github.com/repos/${repo}${path}`, {
    ...options,
    headers: {
      Accept: "application/vnd.github+json",
      Authorization: `Bearer ${token}`,
      "X-GitHub-Api-Version": "2022-11-28",
      ...(options.body ? { "Content-Type": "application/json" } : {}),
      ...(options.headers || {}),
    },
  });
  if (resp.status === 204) return null;
  const data = await resp.json().catch(() => ({}));
  if (!resp.ok) {
    throw new Error(data.message || `GitHub API 错误 (HTTP ${resp.status})`);
  }
  return data;
}

async function ghRequest(path, options = {}) {
  return ghRequestRepo(state.gh.repo, path, options);
}

function renderGhPill() {
  const pill = document.getElementById("gh-status-pill");
  if (state.gh.repo && state.gh.token) {
    pill.textContent = `已连接 ${state.gh.repo}`;
    pill.className = "pill pill-ok";
  } else {
    pill.textContent = "未连接 GitHub";
    pill.className = "pill pill-muted";
  }
}

// ---------------- Tab 1: Digest Reader ----------------

async function loadIndex() {
  const dateSel = document.getElementById("select-date");
  try {
    const resp = await fetch(`${API_ROOT}/index.json`, { cache: "no-store" });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    state.index = await resp.json();
    dateSel.innerHTML = "";
    const digests = state.index.digests || [];
    if (!digests.length) {
      renderEmptyDigest("尚未生成任何简报数据，请先触发一次 GitHub Actions 运行。");
      return;
    }
    for (const d of digests) {
      dateSel.append(el("option", { value: d.date, text: `${d.date} (${d.selected_count} 条)` }));
    }
    await loadDigest(digests[0].date);
  } catch (err) {
    renderEmptyDigest(`加载简报索引失败：${err.message}`);
  }
}

async function loadDigest(date) {
  try {
    const resp = await fetch(`${API_ROOT}/digests/${encodeURIComponent(date)}.json`, { cache: "no-store" });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    state.currentDigest = await resp.json();

    const langSel = document.getElementById("select-lang");
    langSel.innerHTML = "";
    for (const lang of state.currentDigest.languages || ["zh"]) {
      langSel.append(el("option", { value: lang, text: lang.toUpperCase() }));
    }

    const profSel = document.getElementById("select-profile");
    profSel.innerHTML = "";
    profSel.append(el("option", { value: "all", text: "全部 Profile" }));
    for (const p of state.currentDigest.profiles || []) {
      profSel.append(el("option", { value: p, text: p }));
    }

    renderDigest();
  } catch (err) {
    renderEmptyDigest(`加载 ${date} 简报失败：${err.message}`);
  }
}

function renderEmptyDigest(msg) {
  document.getElementById("digest-stats").innerHTML = "";
  const list = document.getElementById("digest-list");
  list.innerHTML = "";
  list.append(el("div", { class: "empty-state", text: msg }));
}

function renderDigest() {
  const digest = state.currentDigest;
  if (!digest) return;
  const lang = document.getElementById("select-lang").value || (digest.languages?.[0] ?? "zh");
  const profileFilter = document.getElementById("select-profile").value;
  const minScore = parseFloat(document.getElementById("input-min-score").value || "0");
  const query = (document.getElementById("input-search").value || "").trim().toLowerCase();

  const items = (digest.items || []).filter((item) => {
    if (profileFilter !== "all" && item.profile !== profileFilter) return false;
    if ((item.score ?? 0) < minScore) return false;
    if (query) {
      const artifact = item.artifacts?.[lang];
      const hay = [
        item.title,
        artifact?.title || "",
        item.source_label || "",
        item.category || "",
        (item.tags || []).join(" "),
        (artifact?.blocks || []).map((b) => b.content).join(" "),
      ]
        .join(" ")
        .toLowerCase();
      if (!hay.includes(query)) return false;
    }
    return true;
  });

  const statsEl = document.getElementById("digest-stats");
  statsEl.innerHTML = "";
  const avgScore = items.length
    ? (items.reduce((acc, i) => acc + (i.score || 0), 0) / items.length).toFixed(1)
    : "-";
  const stats = [
    ["期次日期", digest.date],
    ["抓取总量", `${digest.total_fetched} 条`],
    ["当前筛选展示", `${items.length} / ${digest.selected_count} 条`],
    ["平均评分", avgScore],
  ];
  for (const [label, val] of stats) {
    statsEl.append(
      el("div", { class: "stat-box" }, [
        el("div", { class: "stat-label", text: label }),
        el("div", { class: "stat-value", text: String(val) }),
      ])
    );
  }

  const list = document.getElementById("digest-list");
  list.innerHTML = "";
  if (!items.length) {
    list.append(el("div", { class: "empty-state", text: "没有符合筛选条件的情报条目。" }));
    return;
  }

  for (const item of items) {
    const artifact = item.artifacts?.[lang] || Object.values(item.artifacts || {})[0];
    const displayTitle = artifact?.title || item.title;
    const score = item.score != null ? Number(item.score).toFixed(1) : "-";
    const scoreClass = item.score >= 8.5 ? "pill-ok" : item.score >= 7 ? "pill-accent" : "pill-muted";

    const metaNodes = [
      el("span", { class: `pill ${scoreClass}`, text: `评分 ${score}` }),
      item.profile ? el("span", { class: "pill pill-muted", text: item.profile }) : null,
      el("span", { text: `${item.source_type} / ${item.source_label || "unknown"}` }),
      ...(item.tags || []).map((t) => el("span", { class: "pill pill-muted", text: `#${t}` })),
    ];

    const blocksWrap = el("div", { class: "news-blocks" });
    if (artifact?.blocks?.length) {
      for (const block of artifact.blocks) {
        blocksWrap.append(
          el("div", { class: "news-block" }, [
            el("div", { class: "news-block-title", text: block.title || block.id }),
            el("div", { text: block.content }),
          ])
        );
      }
    } else if (item.analysis_summary) {
      blocksWrap.append(
        el("div", { class: "news-block" }, [
          el("div", { class: "news-block-title", text: "摘要" }),
          el("div", { text: item.analysis_summary }),
        ])
      );
    }

    const card = el("article", { class: "news-card" }, [
      el("div", { class: "news-head" }, [
        el("h3", { class: "news-title" }, [
          el("a", {
            href: safeHref(item.url),
            target: "_blank",
            rel: "noopener noreferrer",
            text: displayTitle,
          }),
        ]),
      ]),
      el("div", { class: "news-meta" }, metaNodes),
      blocksWrap,
    ]);
    list.append(card);
  }
}

// ---------------- Tab 2: Runs Dashboard ----------------

async function loadRuns() {
  const wrap = document.getElementById("runs-table-wrap");
  const summaryEl = document.getElementById("runs-summary");
  try {
    const resp = await fetch(`${API_ROOT}/runs.json`, { cache: "no-store" });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    state.runs = await resp.json();
    const runs = state.runs.runs || [];

    const totalRuns = runs.length;
    const successRuns = runs.filter((r) => r.status === "success").length;
    const totalTokens = runs.reduce((acc, r) => acc + (r.token_usage?.total_tokens || 0), 0);
    const latest = runs[0];

    summaryEl.innerHTML = "";
    for (const [label, val] of [
      ["近 30 次成功率", totalRuns ? `${Math.round((successRuns / totalRuns) * 100)}% (${successRuns}/${totalRuns})` : "-"],
      ["累计 Token 消耗", totalTokens.toLocaleString()],
      ["最近执行日期", latest?.date || "-"],
      ["最近入选条数", latest ? `${latest.selected_count} / ${latest.total_fetched}` : "-"],
    ]) {
      summaryEl.append(
        el("div", { class: "stat-box" }, [
          el("div", { class: "stat-label", text: label }),
          el("div", { class: "stat-value", text: val }),
        ])
      );
    }

    wrap.innerHTML = "";
    if (!runs.length) {
      wrap.append(el("div", { class: "empty-state", text: "暂无运行日志。" }));
      return;
    }

    const tbody = el("tbody");
    for (const run of runs) {
      const statusCls = run.status === "success" ? "pill-ok" : "pill-err";
      const sources = (run.fetch_report?.sources || []).map((s) => {
        const cls = s.status === "success" ? "pill-ok" : s.status === "partial_failure" ? "pill-warn" : s.status === "empty" ? "pill-muted" : "pill-err";
        return el("span", { class: `pill ${cls}`, text: `${s.source}:${s.item_count}` });
      });
      const notifs = (run.notifications || []).map((n) => {
        const cls = n.status === "success" ? "pill-ok" : n.status === "skipped" ? "pill-muted" : "pill-err";
        return el("span", { class: `pill ${cls}`, text: `${n.name}(${n.status})` });
      });
      const guard = run.real200_guard;
      const guardText = guard?.enabled
        ? `检${guard.checked} / 拦${guard.dropped}`
        : "-";
      tbody.append(
        el("tr", {}, [
          el("td", { text: run.date || "-" }),
          el("td", {}, [el("span", { class: `pill ${statusCls}`, text: run.status })]),
          el("td", { text: `${run.selected_count ?? 0} / ${run.total_fetched ?? 0}` }),
          el("td", { text: guardText }),
          el("td", { text: (run.token_usage?.total_tokens || 0).toLocaleString() }),
          el("td", {}, [el("div", { class: "btn-group" }, sources.length ? sources : [el("span", { class: "muted", text: "-" })])]),
          el("td", {}, [el("div", { class: "btn-group" }, notifs.length ? notifs : [el("span", { class: "muted", text: "-" })])]),
        ])
      );
    }

    wrap.append(
      el("table", {}, [
        el("thead", {}, [
          el("tr", {}, [
            el("th", { text: "日期" }),
            el("th", { text: "状态" }),
            el("th", { text: "入选/抓取" }),
            el("th", { text: "real200 门禁" }),
            el("th", { text: "Tokens" }),
            el("th", { text: "各源抓取" }),
            el("th", { text: "多通道推送" }),
          ]),
        ]),
        tbody,
      ])
    );
  } catch (err) {
    wrap.innerHTML = "";
    wrap.append(el("div", { class: "empty-state", text: `加载运行日志失败：${err.message}` }));
  }
}

// ---------------- Tab 2.5: real200 Site Health Monitor ----------------

async function loadReal200Data() {
  const repo = (document.getElementById("r200-repo").value || "grantleyzyf-spec/real200").trim();
  const wrap = document.getElementById("r200-table-wrap");
  try {
    const resp = await fetch(`https://raw.githubusercontent.com/${repo}/main/benchmarks/latest.json`, {
      cache: "no-store",
    });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    state.real200 = await resp.json();

    const catSel = document.getElementById("r200-category");
    const prevCat = catSel.value || "all";
    catSel.innerHTML = "";
    catSel.append(el("option", { value: "all", text: "全部分类" }));
    for (const c of state.real200.categories || []) {
      catSel.append(el("option", { value: c.name, text: `${c.name} (${c.count})` }));
    }
    catSel.value = prevCat;

    renderReal200();
  } catch (err) {
    wrap.innerHTML = "";
    wrap.append(el("div", { class: "empty-state", text: `拉取 real200 实测数据失败：${err.message}` }));
  }
}

function renderReal200() {
  const data = state.real200;
  if (!data) return;
  const sum = data.summary || {};
  document.getElementById("r200-updated").textContent = data.generated_at
    ? `审计时间：${new Date(data.generated_at).toLocaleString()}`
    : "";

  const statsEl = document.getElementById("r200-stats");
  statsEl.innerHTML = "";
  for (const [label, val] of [
    ["监测站点数", String(data.count ?? (data.sites || []).length)],
    ["全网平均分", `${sum.avg_score ?? "-"} / 100`],
    ["Clean A 站点", `${sum.clean_a_count ?? "-"} 站`],
    ["满分 100 站点", `${sum.perfect_100_count ?? "-"} 站`],
    ["Ghost-200 漏油站", `${sum.ghost_leak_sites ?? 0} 站 (${sum.total_ghost_leaks ?? 0} 处)`],
  ]) {
    statsEl.append(
      el("div", { class: "stat-box" }, [
        el("div", { class: "stat-label", text: label }),
        el("div", { class: "stat-value", text: val }),
      ])
    );
  }

  const cat = document.getElementById("r200-category").value || "all";
  const query = (document.getElementById("r200-search").value || "").trim().toLowerCase();
  const onlyIssues = document.getElementById("r200-only-issues").checked;

  const sites = (data.sites || [])
    .filter((s) => {
      if (cat !== "all" && s.category !== cat) return false;
      if (onlyIssues && (s.score ?? 100) >= 85 && !(s.ghost_200_leaks > 0) && !(s.p0 > 0)) {
        return false;
      }
      if (query) {
        const hay = [
          s.name,
          s.host,
          s.input_url,
          s.category,
          (s.findings || []).map((f) => `${f.code} ${f.message}`).join(" "),
        ]
          .join(" ")
          .toLowerCase();
        if (!hay.includes(query)) return false;
      }
      return true;
    })
    .sort((a, b) => (a.score ?? 0) - (b.score ?? 0));

  const wrap = document.getElementById("r200-table-wrap");
  wrap.innerHTML = "";
  if (!sites.length) {
    wrap.append(el("div", { class: "empty-state", text: "没有符合条件的站点。" }));
    return;
  }

  const tbody = el("tbody");
  for (const s of sites) {
    const score = s.score ?? 0;
    const gradeCls = score >= 90 ? "pill-ok" : score >= 75 ? "pill-warn" : "pill-err";
    const leakCls = (s.ghost_200_leaks || 0) > 0 ? "pill-err" : "pill-ok";
    const botEntries = Object.entries(s.bot_access || {});
    const allowedBots = botEntries.filter(([, v]) => String(v).toLowerCase() === "allowed").length;
    const codes = (s.findings || []).slice(0, 3).map((f) => f.code).join(", ") || "ALL_CLEAR";
    const reportUrl = `https://makeplum.com/real200/?url=${encodeURIComponent(s.input_url || s.final_url || "")}`;

    tbody.append(
      el("tr", {}, [
        el("td", {}, [
          el("a", {
            href: safeHref(s.input_url || s.final_url),
            target: "_blank",
            rel: "noopener noreferrer",
            text: s.name || s.host,
          }),
          el("div", { class: "muted", text: s.category || "" }),
        ]),
        el("td", {}, [el("span", { class: `pill ${gradeCls}`, text: `${s.grade || "-"} (${score})` })]),
        el("td", { text: `${s.http_status ?? "-"} / ${s.ttfb_ms ?? "-"}ms` }),
        el("td", {}, [el("span", { class: `pill ${leakCls}`, text: String(s.ghost_200_leaks ?? 0) })]),
        el("td", { text: botEntries.length ? `${allowedBots}/${botEntries.length}` : "-" }),
        el("td", { text: codes }),
        el("td", {}, [
          el("a", {
            href: safeHref(reportUrl),
            target: "_blank",
            rel: "noopener noreferrer",
            text: "完整报告 ↗",
          }),
        ]),
      ])
    );
  }

  wrap.append(
    el("table", {}, [
      el("thead", {}, [
        el("tr", {}, [
          el("th", { text: "站点" }),
          el("th", { text: "评级/分数" }),
          el("th", { text: "HTTP / TTFB" }),
          el("th", { text: "Ghost-200" }),
          el("th", { text: "AI 爬虫放行" }),
          el("th", { text: "主要诊断码" }),
          el("th", { text: "操作" }),
        ]),
      ]),
      tbody,
    ])
  );
}

async function dispatchReal200Benchmark() {
  try {
    const repo = (document.getElementById("r200-repo").value || "grantleyzyf-spec/real200").trim();
    await ghRequestRepo(repo, "/actions/workflows/daily-benchmark.yml/dispatches", {
      method: "POST",
      body: JSON.stringify({ ref: "main" }),
    });
    showToast(`已触发 ${repo} 的 daily-benchmark.yml 重测`);
  } catch (err) {
    showToast(`触发失败：${err.message}（确认 PAT 已授权该仓库 Actions 写权限）`, true);
  }
}

async function addReal200Target() {
  try {
    const repo = (document.getElementById("r200-repo").value || "grantleyzyf-spec/real200").trim();
    const name = document.getElementById("r200-add-name").value.trim();
    const url = document.getElementById("r200-add-url").value.trim();
    const category = document.getElementById("r200-add-cat").value;
    if (!name || !url.startsWith("http")) {
      return showToast("请填写站点名称和合法的 http(s):// URL", true);
    }
    const data = await ghRequestRepo(repo, "/contents/benchmarks/targets.json?ref=main");
    const targets = JSON.parse(base64ToUtf8(data.content));
    if (!Array.isArray(targets)) throw new Error("targets.json 格式不是数组");
    const norm = url.replace(/\/+$/, "").toLowerCase();
    if (targets.some((t) => String(t.url || "").replace(/\/+$/, "").toLowerCase() === norm)) {
      return showToast("该 URL 已在 real200 监控列表中");
    }
    targets.push({ name, url, category });
    await ghRequestRepo(repo, "/contents/benchmarks/targets.json", {
      method: "PUT",
      body: JSON.stringify({
        message: `chore(benchmark): add ${name} via Horizon Studio admin`,
        content: utf8ToBase64(JSON.stringify(targets, null, 2) + "\n"),
        branch: "main",
        sha: data.sha,
      }),
    });
    document.getElementById("r200-add-name").value = "";
    document.getElementById("r200-add-url").value = "";
    showToast(`已将 ${name} 添加到 ${repo}/benchmarks/targets.json`);
  } catch (err) {
    showToast(`添加失败：${err.message}`, true);
  }
}

// ---------------- Tab 3: Config Editor (GitHub API) ----------------

const CHINESE_DEFAULTS = [
  { name: "v2ex", enabled: true, limit: 20, category: "cn-tech", profile: "cn-tech" },
  { name: "juejin", enabled: true, limit: 20, category: "cn-tech", profile: "cn-tech" },
  { name: "kr36", enabled: true, limit: 20, category: "cn-tech", profile: "cn-tech" },
  { name: "cls", enabled: false, limit: 20, category: "cn-finance", profile: "finance-news" },
];

async function loadConfigFromGitHub() {
  try {
    const path = encodeURIComponent(state.gh.configPath).replace(/%2F/g, "/");
    const data = await ghRequest(`/contents/${path}?ref=${encodeURIComponent(state.gh.branch)}`);
    state.configSha = data.sha;
    state.configObj = JSON.parse(base64ToUtf8(data.content));
    populateConfigForm(state.configObj);
    document.getElementById("cfg-raw-json").value = JSON.stringify(state.configObj, null, 2);
    showToast("已从 GitHub 拉取最新配置");
  } catch (err) {
    showToast(err.message, true);
  }
}

function populateConfigForm(cfg) {
  const ai = cfg.ai || {};
  document.getElementById("cfg-ai-enabled").checked = ai.enabled !== false;
  document.getElementById("cfg-ai-provider").value = ai.provider || "deepseek";
  document.getElementById("cfg-ai-model").value = ai.model || "";
  document.getElementById("cfg-ai-key-env").value = ai.api_key_env || "";
  document.getElementById("cfg-ai-chain").value = ai.provider_chain || "";
  document.getElementById("cfg-ai-langs").value = (ai.languages || ["zh"]).join(",");
  document.getElementById("cfg-ai-concurrency").value = ai.analysis_concurrency || 4;

  const cn = cfg.sources?.chinese || { enabled: false, providers: CHINESE_DEFAULTS };
  document.getElementById("cfg-cn-enabled").checked = Boolean(cn.enabled);
  renderChineseRows(cn.providers?.length ? cn.providers : CHINESE_DEFAULTS);

  renderRssRows(cfg.sources?.rss || []);

  const notif = cfg.notifications || { enabled: false, channels: [] };
  document.getElementById("cfg-notif-enabled").checked = Boolean(notif.enabled);
  renderChannelRows(notif.channels || []);

  document.getElementById("cfg-r200-source-enabled").checked = Boolean(cfg.sources?.real200?.enabled);
  document.getElementById("cfg-r200-guard-enabled").checked = Boolean(cfg.real200_guard?.enabled);
}

function renderChineseRows(providers) {
  const wrap = document.getElementById("cfg-cn-list");
  wrap.innerHTML = "";
  for (const p of providers) {
    const enabledBox = el("input", { type: "checkbox" });
    enabledBox.checked = p.enabled !== false;
    const row = el("div", { class: "item-row", "data-cn-name": p.name }, [
      el("label", { class: "switch-label" }, [enabledBox, el("strong", { text: p.name.toUpperCase() })]),
      el("input", { type: "number", "data-k": "limit", value: p.limit ?? 20, placeholder: "条数上限" }),
      el("input", { type: "text", "data-k": "profile", value: p.profile || "cn-tech", placeholder: "Profile" }),
      el("input", { type: "text", "data-k": "category", value: p.category || "cn-tech", placeholder: "分类" }),
      el("input", { type: "text", "data-k": "endpoint", value: p.endpoint || "", placeholder: "可选自定义/代理 Endpoint" }),
    ]);
    wrap.append(row);
  }
}

function renderRssRows(rssList) {
  const wrap = document.getElementById("cfg-rss-list");
  wrap.innerHTML = "";
  for (const item of rssList) {
    wrap.append(createRssRow(item));
  }
}

function createRssRow(item = {}) {
  const enabledBox = el("input", { type: "checkbox", "data-k": "enabled" });
  enabledBox.checked = item.enabled !== false;
  const row = el("div", { class: "item-row" }, [
    el("label", { class: "switch-label" }, [enabledBox, el("span", { text: "启用" })]),
    el("input", { type: "text", "data-k": "name", value: item.name || "", placeholder: "名称（如 少数派）" }),
    el("input", { type: "text", "data-k": "url", value: item.url || "", placeholder: "RSS URL" }),
    el("input", { type: "text", "data-k": "profile", value: item.profile || "cn-tech", placeholder: "Profile" }),
    el("input", { type: "text", "data-k": "category", value: item.category || "cn-tech", placeholder: "分类" }),
    el("button", { class: "btn btn-danger btn-sm", text: "删除", onclick: () => row.remove() }),
  ]);
  return row;
}

function renderChannelRows(channels) {
  const wrap = document.getElementById("cfg-channel-list");
  wrap.innerHTML = "";
  for (const ch of channels) {
    wrap.append(createChannelRow(ch));
  }
}

function createChannelRow(ch = {}) {
  const enabledBox = el("input", { type: "checkbox", "data-k": "enabled" });
  enabledBox.checked = ch.enabled !== false;
  const typeSel = el("select", { "data-k": "type" }, [
    ...["wecom", "feishu", "dingtalk", "telegram", "bark", "pushplus", "serverchan", "custom"].map((t) => {
      const opt = el("option", { value: t, text: t });
      if ((ch.type || "wecom") === t) opt.selected = true;
      return opt;
    }),
  ]);
  const row = el("div", { class: "item-row" }, [
    el("label", { class: "switch-label" }, [enabledBox, el("span", { text: "启用" })]),
    el("input", { type: "text", "data-k": "name", value: ch.name || "", placeholder: "通道名（如 企微群）" }),
    typeSel,
    el("input", { type: "text", "data-k": "url_env", value: ch.url_env || "", placeholder: "URL 环境变量名" }),
    el("input", { type: "text", "data-k": "token_env", value: ch.token_env || "", placeholder: "Token 环境变量名" }),
    el("input", { type: "text", "data-k": "secret_env", value: ch.secret_env || "", placeholder: "Secret/加签 环境变量名" }),
    el("input", { type: "text", "data-k": "chat_id_env", value: ch.chat_id_env || "", placeholder: "ChatID 环境变量名" }),
    el("button", { class: "btn btn-danger btn-sm", text: "删除", onclick: () => row.remove() }),
  ]);
  return row;
}

function collectConfigFromForm() {
  const base = state.configObj ? structuredClone(state.configObj) : { ai: {}, sources: {} };
  base.ai = base.ai || {};
  base.ai.enabled = document.getElementById("cfg-ai-enabled").checked;
  base.ai.provider = document.getElementById("cfg-ai-provider").value;
  base.ai.model = document.getElementById("cfg-ai-model").value.trim();
  base.ai.api_key_env = document.getElementById("cfg-ai-key-env").value.trim();
  const chain = document.getElementById("cfg-ai-chain").value.trim();
  if (chain) base.ai.provider_chain = chain;
  else delete base.ai.provider_chain;
  base.ai.languages = document
    .getElementById("cfg-ai-langs")
    .value.split(",")
    .map((s) => s.trim())
    .filter(Boolean);
  base.ai.analysis_concurrency = parseInt(document.getElementById("cfg-ai-concurrency").value || "4", 10);

  base.sources = base.sources || {};
  const cnProviders = [];
  for (const row of document.querySelectorAll("#cfg-cn-list .item-row")) {
    const endpoint = row.querySelector('[data-k="endpoint"]').value.trim();
    const item = {
      name: row.dataset.cnName,
      enabled: row.querySelector('input[type="checkbox"]').checked,
      limit: parseInt(row.querySelector('[data-k="limit"]').value || "20", 10),
      profile: row.querySelector('[data-k="profile"]').value.trim() || "cn-tech",
      category: row.querySelector('[data-k="category"]').value.trim() || "cn-tech",
    };
    if (endpoint) item.endpoint = endpoint;
    cnProviders.push(item);
  }
  base.sources.chinese = {
    enabled: document.getElementById("cfg-cn-enabled").checked,
    providers: cnProviders,
  };

  const rssItems = [];
  for (const row of document.querySelectorAll("#cfg-rss-list .item-row")) {
    const name = row.querySelector('[data-k="name"]').value.trim();
    const url = row.querySelector('[data-k="url"]').value.trim();
    if (!name || !url) continue;
    rssItems.push({
      name,
      url,
      enabled: row.querySelector('[data-k="enabled"]').checked,
      profile: row.querySelector('[data-k="profile"]').value.trim() || "cn-tech",
      category: row.querySelector('[data-k="category"]').value.trim() || "cn-tech",
      content_extractor: "trafilatura",
    });
  }
  base.sources.rss = rssItems;

  const channels = [];
  for (const row of document.querySelectorAll("#cfg-channel-list .item-row")) {
    const name = row.querySelector('[data-k="name"]').value.trim();
    if (!name) continue;
    const ch = {
      name,
      type: row.querySelector('[data-k="type"]').value,
      enabled: row.querySelector('[data-k="enabled"]').checked,
    };
    for (const k of ["url_env", "token_env", "secret_env", "chat_id_env"]) {
      const v = row.querySelector(`[data-k="${k}"]`).value.trim();
      if (v) ch[k] = v;
    }
    channels.push(ch);
  }
  base.notifications = {
    enabled: document.getElementById("cfg-notif-enabled").checked,
    channels,
  };
  base.sources.real200 = {
    ...(base.sources.real200 || {
      benchmark_url: "https://raw.githubusercontent.com/grantleyzyf-spec/real200/main/benchmarks/latest.json",
      include_diffs: true,
      include_ghost_leaks: true,
      max_score_alert: 80,
      min_score_delta: 3,
      max_items: 6,
      category: "site-truth",
      profile: "cn-tech",
    }),
    enabled: document.getElementById("cfg-r200-source-enabled").checked,
  };
  base.real200_guard = {
    ...(base.real200_guard || {
      min_words: 20,
      drop_on_http_error: true,
      drop_soft_404: true,
      timeout_sec: 8.0,
      concurrency: 6,
      max_urls: 40,
    }),
    enabled: document.getElementById("cfg-r200-guard-enabled").checked,
  };
  return base;
}

async function saveConfigToGitHub() {
  try {
    let payloadObj;
    if (state.rawMode) {
      payloadObj = JSON.parse(document.getElementById("cfg-raw-json").value);
    } else {
      payloadObj = collectConfigFromForm();
    }
    const contentText = JSON.stringify(payloadObj, null, 2) + "\n";
    const path = encodeURIComponent(state.gh.configPath).replace(/%2F/g, "/");
    const body = {
      message: "chore(admin): update Horizon config via web admin",
      content: utf8ToBase64(contentText),
      branch: state.gh.branch,
      ...(state.configSha ? { sha: state.configSha } : {}),
    };
    const res = await ghRequest(`/contents/${path}`, {
      method: "PUT",
      body: JSON.stringify(body),
    });
    state.configSha = res.content?.sha || state.configSha;
    state.configObj = payloadObj;
    document.getElementById("cfg-raw-json").value = contentText;
    showToast("配置已成功提交到 GitHub");
  } catch (err) {
    showToast(`保存失败：${err.message}`, true);
  }
}

// ---------------- Tab 4: Profiles & Actions Dispatch ----------------

async function loadProfileFile() {
  try {
    const profileId = document.getElementById("profile-select-id").value;
    const file = document.getElementById("profile-select-file").value;
    const path = `profiles/${profileId}/${file}`;
    const data = await ghRequest(`/contents/${path}?ref=${encodeURIComponent(state.gh.branch)}`);
    state.profileSha = data.sha;
    document.getElementById("profile-editor").value = base64ToUtf8(data.content);
    showToast(`已读取 ${path}`);
  } catch (err) {
    showToast(err.message, true);
  }
}

async function saveProfileFile() {
  try {
    const profileId = document.getElementById("profile-select-id").value;
    const file = document.getElementById("profile-select-file").value;
    const text = document.getElementById("profile-editor").value;
    if (file.endsWith(".json")) JSON.parse(text);
    const path = `profiles/${profileId}/${file}`;
    const res = await ghRequest(`/contents/${path}`, {
      method: "PUT",
      body: JSON.stringify({
        message: `chore(profile): update ${path} via web admin`,
        content: utf8ToBase64(text),
        branch: state.gh.branch,
        ...(state.profileSha ? { sha: state.profileSha } : {}),
      }),
    });
    state.profileSha = res.content?.sha || state.profileSha;
    showToast(`已保存 ${path} 到 GitHub`);
  } catch (err) {
    showToast(`提交失败：${err.message}`, true);
  }
}

async function triggerWorkflow() {
  try {
    const workflow = document.getElementById("dispatch-workflow").value.trim() || "daily-summary.yml";
    const hours = document.getElementById("dispatch-hours").value || "24";
    const aiMode = document.getElementById("dispatch-ai-mode").value || "auto";
    await ghRequest(`/actions/workflows/${encodeURIComponent(workflow)}/dispatches`, {
      method: "POST",
      body: JSON.stringify({
        ref: state.gh.branch,
        inputs: { hours: String(hours), ai_mode: aiMode },
      }),
    });
    showToast("已触发 GitHub Actions，几秒后自动刷新状态");
    setTimeout(refreshActionRuns, 2500);
  } catch (err) {
    showToast(`触发失败：${err.message}`, true);
  }
}

async function refreshActionRuns() {
  const container = document.getElementById("actions-runs-list");
  if (!state.gh.repo || !state.gh.token) {
    container.innerHTML = "";
    container.append(el("div", { class: "muted", text: "连接 GitHub 后可查看最新 Actions 运行状态。" }));
    return;
  }
  try {
    const data = await ghRequest("/actions/runs?per_page=5");
    container.innerHTML = "";
    for (const run of data.workflow_runs || []) {
      const badgeCls =
        run.conclusion === "success"
          ? "pill-ok"
          : run.status !== "completed"
          ? "pill-warn"
          : "pill-err";
      const label = run.conclusion || run.status;
      container.append(
        el("div", { class: "action-item" }, [
          el("div", {}, [
            el("strong", { text: `${run.name} #${run.run_number}` }),
            el("div", { class: "muted", text: `${run.event} · ${new Date(run.created_at).toLocaleString()}` }),
          ]),
          el("div", { class: "btn-group" }, [
            el("span", { class: `pill ${badgeCls}`, text: label }),
            el("a", { href: safeHref(run.html_url), target: "_blank", rel: "noopener noreferrer", text: "日志 ↗" }),
          ]),
        ])
      );
    }
  } catch (err) {
    container.innerHTML = "";
    container.append(el("div", { class: "muted", text: `拉取状态失败：${err.message}` }));
  }
}

// ---------------- Init & Event Wiring ----------------

function initTabs() {
  for (const btn of document.querySelectorAll(".tab")) {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById(`tab-${btn.dataset.tab}`).classList.add("active");
      if (btn.dataset.tab === "profiles") refreshActionRuns();
      if (btn.dataset.tab === "real200" && !state.real200) loadReal200Data();
    });
  }
}

function initModal() {
  const modal = document.getElementById("gh-modal");
  const open = () => {
    document.getElementById("gh-repo").value = state.gh.repo;
    document.getElementById("gh-branch").value = state.gh.branch;
    document.getElementById("gh-config-path").value = state.gh.configPath;
    document.getElementById("gh-token").value = state.gh.token;
    modal.classList.remove("hidden");
  };
  const close = () => modal.classList.add("hidden");

  document.getElementById("btn-open-gh").addEventListener("click", open);
  document.getElementById("btn-close-gh").addEventListener("click", close);
  modal.querySelector(".modal-backdrop").addEventListener("click", close);

  document.getElementById("btn-clear-gh").addEventListener("click", () => {
    saveGhSettings({ repo: "", branch: "main", configPath: "data/config.github.json", token: "" });
    close();
    showToast("已清除本机保存的 GitHub 凭据");
  });

  document.getElementById("btn-save-gh").addEventListener("click", async () => {
    const next = {
      repo: document.getElementById("gh-repo").value.trim(),
      branch: document.getElementById("gh-branch").value.trim() || "main",
      configPath: document.getElementById("gh-config-path").value.trim() || "data/config.github.json",
      token: document.getElementById("gh-token").value.trim(),
    };
    saveGhSettings(next);
    try {
      await ghRequest("");
      close();
      showToast(`已成功连接 ${next.repo}`);
      loadConfigFromGitHub();
      refreshActionRuns();
    } catch (err) {
      showToast(`连接验证失败：${err.message}`, true);
    }
  });
}

function bindEvents() {
  document.getElementById("select-date").addEventListener("change", (e) => loadDigest(e.target.value));
  document.getElementById("select-lang").addEventListener("change", renderDigest);
  document.getElementById("select-profile").addEventListener("change", renderDigest);
  document.getElementById("input-search").addEventListener("input", renderDigest);
  document.getElementById("input-min-score").addEventListener("input", (e) => {
    document.getElementById("min-score-label").textContent = e.target.value;
    renderDigest();
  });
  document.getElementById("btn-copy-md").addEventListener("click", async () => {
    const lang = document.getElementById("select-lang").value;
    const md = state.currentDigest?.markdown?.[lang];
    if (!md) return showToast("当前期次未包含 Markdown 原文", true);
    await navigator.clipboard.writeText(md);
    showToast("已复制 Markdown 到剪贴板");
  });
  document.getElementById("btn-reload-runs").addEventListener("click", loadRuns);
  document.getElementById("btn-load-config").addEventListener("click", loadConfigFromGitHub);
  document.getElementById("btn-save-config").addEventListener("click", saveConfigToGitHub);
  document.getElementById("btn-toggle-raw").addEventListener("click", () => {
    state.rawMode = !state.rawMode;
    document.getElementById("config-visual-editor").classList.toggle("hidden", state.rawMode);
    document.getElementById("config-raw-editor").classList.toggle("hidden", !state.rawMode);
    if (state.rawMode) {
      document.getElementById("cfg-raw-json").value = JSON.stringify(collectConfigFromForm(), null, 2);
    } else {
      try {
        state.configObj = JSON.parse(document.getElementById("cfg-raw-json").value);
        populateConfigForm(state.configObj);
      } catch (err) {
        showToast(`JSON 格式有误：${err.message}`, true);
        state.rawMode = true;
      }
    }
  });
  document.getElementById("btn-add-rss").addEventListener("click", () => {
    document.getElementById("cfg-rss-list").append(createRssRow());
  });
  document.getElementById("btn-add-channel").addEventListener("click", () => {
    document.getElementById("cfg-channel-list").append(createChannelRow());
  });
  document.getElementById("btn-load-profile").addEventListener("click", loadProfileFile);
  document.getElementById("btn-save-profile").addEventListener("click", saveProfileFile);
  document.getElementById("btn-dispatch").addEventListener("click", triggerWorkflow);
  document.getElementById("btn-refresh-actions").addEventListener("click", refreshActionRuns);
  document.getElementById("btn-reload-r200").addEventListener("click", loadReal200Data);
  document.getElementById("btn-dispatch-r200").addEventListener("click", dispatchReal200Benchmark);
  document.getElementById("btn-r200-add-target").addEventListener("click", addReal200Target);
  document.getElementById("r200-category").addEventListener("change", renderReal200);
  document.getElementById("r200-search").addEventListener("input", renderReal200);
  document.getElementById("r200-only-issues").addEventListener("change", renderReal200);
}

initTabs();
initModal();
renderGhPill();
bindEvents();
loadIndex();
loadRuns();
