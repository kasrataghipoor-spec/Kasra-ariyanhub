document.addEventListener('DOMContentLoaded', () => {

    /* ---------- 1) انیمیشن نوبار هنگام اسکرول ---------- */
    const target = document.getElementById('target');
    if (target) {
        const scrollClasses   = ['top-4', 'max-w-6xl', 'mx-5', 'mt-4', 'bg-white/80', 'border-slate-200/20'];
        const unscrollClasses = ['top-5', 'max-w-7xl', 'mx-1', 'mt-5', 'bg-white/10', 'border-slate-200/10'];

        let isScrolled = false;

        const onScroll = () => {
            const should = window.scrollY > 15;
            if (should === isScrolled) return;          // فقط وقتی حالت عوض شد
            isScrolled = should;

            if (isScrolled) {
                target.classList.remove(...unscrollClasses);
                target.classList.add(...scrollClasses);
            } else {
                target.classList.remove(...scrollClasses);
                target.classList.add(...unscrollClasses);
            }
        };

        window.addEventListener('scroll', onScroll, { passive: true });
        onScroll(); // حالت اولیه
    }

    /* ---------- 2) فعال‌سازی nav-link با IntersectionObserver ---------- */
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('section[id]');
    if (!navLinks.length || !sections.length) return;

    const activeClasses   = ['text-blue-600', 'bg-blue-50', 'font-bold'];
    const inactiveClasses = ['text-slate-600', 'font-medium'];

    let currentId = null;

    function setActive(id) {
        if (id === currentId) return;               // جلوگیری از flicker
        currentId = id;

        navLinks.forEach(link => {
            const isActive = link.getAttribute('href') === '#' + id;
            link.classList.toggle('text-blue-600', isActive);
            link.classList.toggle('bg-blue-50', isActive);
            link.classList.toggle('font-bold', isActive);
            link.classList.toggle('text-slate-600', !isActive);
            link.classList.toggle('font-medium', !isActive);
        });
    }
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) setActive(entry.target.id);
    });
}, {
    rootMargin: '-30% 0px -60% 0px',
    threshold: 0
});

    sections.forEach(sec => observer.observe(sec));

    // حالت اولیه
    if (sections[0]) setActive(sections[0].id);
}); 



const addressBar = document.getElementById("search-tab");

const newtab = document.getElementById("newtab-container");
const newtabbtn = document.getElementById("tab-new1");
const newtabbtn2 = document.getElementById("tab-new2");
const tabImg = document.getElementById("tab-img");
const MAX = 5;

let activeTab = null;

const TAB_NAMES = [
  "آریان هاب | ariyan",
  "دارالترجمه آریان",
  "تهران وکلا",
  "فیلیمو نسخه مناطق محروم",
  "پروژه های احساسی",
];
const TAB_ADDRESSES = [
  "ariyanhub.ir",
  "ariyantranslate.com",
  "tehranvokala.ir",
  "filimo.com",
  "emotional-projects.ir",
];
const TAB_IMAGES = [
  () => `<img src="/static/image.png" class="object-cover object-top w-full h-full" alt="">`,
  () => `<img src="/static/12.png" class="object-cover object-top w-full h-full" alt="">`,
  () => `<div class="p-6 text-slate-700 dark:text-slate-200">محتوای تب تهران وکلا</div>`,
  () => `<video src="/static/filimo.mp4" controls class="w-full h-full"></video>`,
  () => `<section id="tools" dir="rtl" class="relative isolate overflow-hidden bg-white text-black py-20 sm:py-10 px-5 sm:px-10 max-w-7xl rounded-2xl mx-auto mt-2">

        <!-- Background -->
        <div class="absolute inset-0 -z-10 opacity-20 bg-[linear-gradient(rgba(0,255,120,0.12)_1px,transparent_1px),linear-gradient(90deg,rgba(0,255,120,0.12)_1px,transparent_1px)] bg-[size:40px_40px]">
        </div>

        <div class="absolute -top-32 -left-32 -z-10 size-96 rounded-full bg-green-500/10 blur-[120px]"></div>
        <div class="absolute -bottom-32 -right-32 -z-10 size-96 rounded-full bg-emerald-500/10 blur-[120px]"></div>

        <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">

            <!-- Content -->
            <div class="flex flex-col sm:items-start items-center gap-7">

                <span class="flex items-center gap-2 border border-green-500/30 bg-green-500/10 text-green-600 px-4 py-2 rounded-full text-xs font-bold">
                    <span class="size-2 rounded-full bg-green-700 animate-pulse"></span>
                    ARIYAN CYBER TOOLS |<span class="text-amber-400 font-black">ابزار اشتراک پرو</span>
                </span>

                <h2 class="text-4xl sm:text-6xl font-black leading-tight">
                    ابزارهای
                    <span class="text-green-400">سایبری</span>
                    در یک هاب
                </h2>

                <p class="text-slate-400 text-sm sm:text-base leading-9 max-w-xl">
                    مجموعه ای از اسمس بمبر و دیداس و ویروس های کامپیتر استیلر ابزار های تست نفوز و
                    آموزش فعال سازی آنها اسکریپت های پایتونی
                </p>

                <!-- Buttons -->
                <div class="flex flex-wrap gap-3">
                    <a href="#tools" class="bg-green-500 hover:bg-green-400 active:scale-95 transition-all text-black font-black px-7 py-3.5 rounded-xl">
                        مشاهده ابزارها
                    </a>

                    <a href="#cyber-tools" class="border border-green-500/30 hover:bg-green-500/10 transition-all px-7 py-3.5 rounded-xl text-green-400">
                        لیست ابزارهای سایبری
                    </a>
                </div>

                <!-- Categories -->

            </div>

            <!-- Terminal -->
            <div class="relative w-full max-w-xl mx-auto">

                <div class="absolute -inset-2 bg-green-500/10 blur-2xl rounded-3xl"></div>

                <div class="relative bg-[#080f0d] border border-green-500/30 rounded-2xl overflow-hidden shadow-2xl shadow-green-950/40">

                    <!-- Terminal Header -->
                    <div class="flex items-center justify-between px-4 sm:px-5 py-4 border-b border-green-500/20 bg-[#0c1712]">

                        <div class="flex gap-2">
                            <span class="size-3 rounded-full bg-red-500"></span>
                            <span class="size-3 rounded-full bg-yellow-500"></span>
                            <span class="size-3 rounded-full bg-green-500"></span>
                        </div>

                        <span class="text-[10px] sm:text-xs text-green-500 font-mono" dir="ltr">
                            root@ariyan-hub:~/cyber-tools
                        </span>

                        <span class="text-[10px] text-slate-500">TERMINAL</span>
                    </div>

                    <!-- Terminal Body -->
                    <div class="p-5 sm:p-7 font-mono text-xs sm:text-sm leading-8 overflow-x-auto" dir="ltr">

                        <p class="text-green-400">$ ariyan-hub --tools</p>

                        <p class="text-slate-500">[ OK ] smsbomber loaded</p>
                        <p class="text-slate-500">[ OK ] ddos atacker pro loaded</p>
                        <p class="text-slate-500">[ OK ] pc virus loaded</p>
                        <p class="text-slate-500">[ OK ] audit stealer loaded</p>

                        <div class="my-5 border-t border-green-500/10"></div>

                        <p class="text-green-400">$ system.tools --list</p>

                        <div class="flex justify-between gap-4 text-slate-400">
                            <span>SMS bomber plus</span>
                            <span class="text-green-400">READY</span>
                        </div>

                        <div class="flex justify-between gap-4 text-slate-400">
                            <span>DDOs atacker</span>
                            <span class="text-green-400">READY</span>
                        </div>

                        <div class="flex justify-between gap-4 text-slate-400">
                            <span>2989.exe</span>
                            <span class="text-green-400">READY</span>
                        </div>

                        <div class="flex justify-between gap-4 text-slate-400">
                            <span>Password Generator</span>
                            <span class="text-green-400">READY</span>
                        </div>



                    </div>
                </div>

                <!-- Floating Card -->
                <div class="absolute -bottom-5 -left-3 sm:-left-8 bg-[#0c1712] border border-green-500/30 rounded-xl px-5 py-3 shadow-xl">
                    <p class="text-[10px] text-slate-500">ARIYAN HUB</p>
                    <p class="text-green-400 font-black text-lg">CYBER SPACE </p>
                </div>

            </div>
        </div>
    </section>`,
];

const BASE_CLASS =
  "tab flex shrink-0 cursor-pointer items-center gap-2 rounded-t-xl border-x border-t px-3 py-1.5 text-xs font-semibold transition-all border-slate-200/50 bg-white text-slate-700 shadow-sm dark:border-slate-800 dark:bg-slate-900 dark:text-slate-200";

const ACTIVE_CLASS = ["bg-white", "text-slate-900"];
const INACTIVE_CLASS = ["bg-slate-100", "text-slate-300"];

function createTab(index) {
  const tab = document.createElement("div");
  tab.className = BASE_CLASS;
  tab.dataset.index = index;
  tab.dataset.name = TAB_NAMES[index];

  tab.innerHTML = `
    <span class="tab-label">${tab.dataset.name}</span>
    <button class="tab-close text-xs px-1 rounded cursor-pointer" aria-label="حذف">✕</button>
  `;

  tab.addEventListener("click", (e) => {
    if (e.target.closest(".tab-close")) return;
    setActive(tab);
  });

tab.querySelector(".tab-close").addEventListener("click", (e) => {
  e.stopPropagation();

  // پیدا کردن تب قبلی (از نظر DOM) قبل از حذف
  const prev = tab.previousElementSibling;
  const next = tab.nextElementSibling;
  const wasActive = activeTab === tab;

  tab.remove();

  if (wasActive) {
    // اول تب قبلی، اگر نبود تب بعدی، اگر نبود هیچ
    const fallback = prev || next;
    if (fallback) {
      setActive(fallback);
    } else {
      activeTab = null;
      tabImg.innerHTML = "";
    }
  }

  updateButtonState();
});

  return tab;
}

function setActive(tab) {
  newtab.querySelectorAll(".tab").forEach((t) => {
    t.classList.remove(...ACTIVE_CLASS);
    t.classList.add(...INACTIVE_CLASS);
  });

  tab.classList.remove(...INACTIVE_CLASS);
  tab.classList.add(...ACTIVE_CLASS);

  activeTab = tab;

  const index = Number(tab.dataset.index);
  const contentFn = TAB_IMAGES[index];
  if (contentFn) {
    tabImg.innerHTML = contentFn();
  }
    if (addressBar) {
    addressBar.textContent = TAB_ADDRESSES[index] || "Search or enter web address";
  }
}

function updateButtonState() {
  const full = newtab.children.length >= MAX;
  newtabbtn.disabled = full;
  newtabbtn.classList.toggle("opacity-50", full);
  newtabbtn.classList.toggle("cursor-not-allowed", full);
  newtabbtn2.disabled = full;
  newtabbtn2.classList.toggle("opacity-50", full);
  newtabbtn2.classList.toggle("cursor-not-allowed", full);
  if (full) {
    newtabbtn2.innerHTML = `<span class="text-brand-600 text-lg leading-none font-black sm:text-xl">دیگه ندارم چیزی</span>`;
  } else {
    newtabbtn2.innerHTML = `<span class="text-brand-600 text-lg leading-none font-black sm:text-xl">دیدن +</span>`;
  }
}

function nextAvailableIndex() {
  const opened = new Set(
    [...newtab.querySelectorAll(".tab")].map((t) => Number(t.dataset.index))
  );
  for (let i = 0; i < TAB_NAMES.length; i++) {
    if (!opened.has(i)) return i;
  }
  return -1;
}

function addTab() {
  if (newtab.children.length >= MAX) return;
  const index = nextAvailableIndex();
  if (index === -1) return;

  const tab = createTab(index);
  newtab.appendChild(tab);
  setActive(tab);
  updateButtonState();
}

newtabbtn.addEventListener("click", addTab);
newtabbtn2.addEventListener("click", addTab);

const observer = new MutationObserver(updateButtonState);
observer.observe(newtab, { childList: true });

// ---- تب اول به‌صورت پیش‌فرض ----
const firstTab = createTab(0);
newtab.appendChild(firstTab);
setActive(firstTab);
updateButtonState();
const btnCopyTab = document.getElementById("btncopytab");

// ذخیره original یک بار، قبل از listener
if (!btnCopyTab.dataset.original) {
  btnCopyTab.dataset.original = btnCopyTab.innerHTML;
}

btnCopyTab.addEventListener("click", async () => {
  if (!activeTab) return;

  const index = Number(activeTab.dataset.index);
  const address = TAB_ADDRESSES[index] || "";
  if (!address) return;

  const originalHTML = btnCopyTab.dataset.original;

  const showCopied = () => {
    btnCopyTab.innerHTML = "کپی شد ✓";
    setTimeout(() => {
      btnCopyTab.innerHTML = originalHTML;
    }, 1500);
  };

  try {
    await navigator.clipboard.writeText(address);
    showCopied();
  } catch (err) {
    const textarea = document.createElement("textarea");
    textarea.value = address;
    textarea.style.position = "fixed";
    textarea.style.top = "0";
    textarea.style.left = "0";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.focus();
    textarea.select();
    textarea.setSelectionRange(0, address.length);
    document.execCommand("copy");
    document.body.removeChild(textarea);
    showCopied();
  }
});
if (!addressBar.dataset.original) {
  addressBar.dataset.original = addressBar.innerHTML;
}

addressBar.addEventListener("click", async () => {
  if (!activeTab) return;

  const index = Number(activeTab.dataset.index);
  const address = TAB_ADDRESSES[index] || "";
  if (!address) return;

  const originalHTML = addressBar.dataset.original;

  const showCopied = () => {
    addressBar.innerHTML = "کپی شد ✓";
    setTimeout(() => {
      addressBar.innerHTML = originalHTML;
    }, 1500);
  };

  try {
    await navigator.clipboard.writeText(address);
    showCopied();
  } catch (err) {
    const textarea = document.createElement("textarea");
    textarea.value = address;
    textarea.style.position = "fixed";
    textarea.style.top = "0";
    textarea.style.left = "0";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.focus();
    textarea.select();
    textarea.setSelectionRange(0, address.length);
    document.execCommand("copy");
    document.body.removeChild(textarea);
    showCopied();
  }
});
document.addEventListener("DOMContentLoaded", () => {
  const tabs = {
    games: {
      btn: document.getElementById("miniapp-tab-games"),
      panel: document.getElementById("miniapp-panel-games"),
      kasrabackcolor: document.getElementById("kasrabackcolor"),
      active: { bg: "bg-[#f0f3ff]", bg2: "bg-[#6b93ff]", border: "border-[#c7d4ff]", text: "text-[#3b5bdb]" },
      inactive: { bg: "bg-slate-50", border: "border-slate-100", text: "text-slate-700" },
    },
    utilities: {
      btn: document.getElementById("miniapp-tab-utilities"),
      panel: document.getElementById("miniapp-panel-utilities"),
      kasrabackcolor: document.getElementById("kasrabackcolor"),
      active: { bg: "bg-[#fff4e6]", bg2: "bg-[#ffaa00]", border: "border-[#ffb95e]", text: "text-[#1f9d55]" },
      inactive: { bg: "bg-slate-50", border: "border-slate-100", text: "text-slate-700" },
    },
    events: {
      btn: document.getElementById("miniapp-tab-events"),
      panel: document.getElementById("miniapp-panel-events"),
      kasrabackcolor: document.getElementById("kasrabackcolor"),
      active: { bg: "bg-[#e6ffe6]",bg2: "bg-[#33ff52]", border: "border-[#6eff77]", text: "text-[#b45309]" },
      inactive: { bg: "bg-slate-50", border: "border-slate-100", text: "text-slate-700" },
    },
    learning: {
      btn: document.getElementById("miniapp-tab-learning"),
      panel: document.getElementById("miniapp-panel-learning"),
      kasrabackcolor: document.getElementById("kasrabackcolor"),
      active: { bg: "bg-[#f3e8ff]",bg2: "bg-[#fde8ef]", border: "border-[#d8b4fe]", text: "text-[#7e22ce]" },
      inactive: { bg: "bg-slate-50", border: "border-slate-100", text: "text-slate-700" },
    },
    friends: {
      btn: document.getElementById("miniapp-tab-friends"),
      panel: document.getElementById("miniapp-panel-friends"),
      kasrabackcolor: document.getElementById("kasrabackcolor"),
      active: { bg: "bg-[#efe3ff]",bg2: "bg-[#8b40f5]", border: "border-[#e5d1ff]", text: "text-[#be123c]" },
      inactive: { bg: "bg-slate-50", border: "border-slate-100", text: "text-slate-700" },
    },
  };

  const ALL_ACTIVE = Object.values(tabs).flatMap((t) => [t.active.bg, t.active.border, t.active.text, t.active.bg2]);
  const ALL_INACTIVE = Object.values(tabs).flatMap((t) => [t.inactive.bg, t.inactive.border, t.inactive.text]);
  const ALL_COLOR_CLASSES = [...new Set([...ALL_ACTIVE, ...ALL_INACTIVE])];

  function activate(key) {
    Object.entries(tabs).forEach(([tabKey, tab]) => {
      const { btn, panel, active, inactive, kasrabackcolor } = tab;
      if (!btn || !panel) return;

      const isActive = tabKey === key;

      // دکمه
      btn.classList.remove(...ALL_COLOR_CLASSES);
      if (isActive) {
        btn.classList.add(active.bg, active.border, active.text, "scale-105");
        kasrabackcolor.classList.add(active.bg2);
        btn.classList.remove("scale-100");
      } else {
        btn.classList.add(inactive.bg, inactive.border, inactive.text, "scale-100");
        btn.classList.remove("scale-105");
        kasrabackcolor.classList.remove(active.bg2);
      }
      btn.classList.add("transition-all", "duration-300");

      // پنل
      panel.classList.toggle("opacity-100", isActive);
      panel.classList.toggle("opacity-0", !isActive);
      panel.classList.toggle("z-10", isActive);
      panel.classList.toggle("z-0", !isActive);
      panel.classList.toggle("pointer-events-auto", isActive);
      panel.classList.toggle("pointer-events-none", !isActive);
      panel.classList.add("transition-opacity", "duration-300");

      // تصاویر داخل همین پنل (نه با id تکراری)
      const bgImg = panel.querySelector("#img-adadasd");
      const clearImg = panel.querySelector("#img-adadasd2");
      if (bgImg) {
        bgImg.classList.toggle("opacity-100", isActive);
        bgImg.classList.toggle("opacity-0", !isActive);
      }
      if (clearImg) {
        clearImg.classList.toggle("opacity-100", isActive);
        clearImg.classList.toggle("opacity-0", !isActive);
      }
    });
  }

  Object.keys(tabs).forEach((key) => {
    const { btn } = tabs[key];
    if (btn) btn.addEventListener("click", () => activate(key));
  });

  activate("games");
}); 