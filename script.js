const translations = new Map();
const supportedLanguages = new Set(["pt", "en", "es"]);
const htmlLang = { en: "en", pt: "pt-BR", es: "es" };
const ogLocale = { en: "en_US", pt: "pt_BR", es: "es_ES" };
const languageStatus = document.querySelector("#language-status");
const languageButtons = [...document.querySelectorAll("[data-lang]")];

const getNested = (object, path) => path
  .split(".")
  .reduce((value, key) => value?.[key], object);

const safeStorage = {
  get(key) {
    try { return window.localStorage.getItem(key); } catch { return null; }
  },
  set(key, value) {
    try { window.localStorage.setItem(key, value); } catch { /* Language still works without storage. */ }
  }
};

async function getLanguage(language) {
  if (translations.has(language)) return translations.get(language);
  const url = new URL(`content/${language}.json`, document.baseURI);
  const response = await fetch(url, { cache: "no-store" });
  if (!response.ok) throw new Error(`Unable to load ${language} content (${response.status})`);
  const copy = await response.json();
  translations.set(language, copy);
  return copy;
}

function setMeta(selector, value) {
  const element = document.querySelector(selector);
  if (element && typeof value === "string") element.setAttribute("content", value);
}

function applyLanguage(copy, language) {
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const value = getNested(copy, element.dataset.i18n);
    if (typeof value === "string") element.textContent = value;
  });
  document.querySelectorAll("[data-i18n-aria]").forEach((element) => {
    const value = getNested(copy, element.dataset.i18nAria);
    if (typeof value === "string") element.setAttribute("aria-label", value);
  });
  document.querySelectorAll("[data-i18n-alt]").forEach((element) => {
    const value = getNested(copy, element.dataset.i18nAlt);
    if (typeof value === "string") element.setAttribute("alt", value);
  });
  document.querySelectorAll("[data-i18n-src]").forEach((element) => {
    const source = element.dataset.i18nSrc.replace("{lang}", language);
    if (element.getAttribute("src") !== source) element.setAttribute("src", source);
  });
  document.querySelectorAll("[data-i18n-list]").forEach((element) => {
    const value = getNested(copy, element.dataset.i18nList);
    if (typeof value !== "string") return;
    element.replaceChildren(...value.split(" · ").map((item) => {
      const entry = document.createElement("li");
      entry.textContent = item;
      return entry;
    }));
  });

  if (copy.meta) {
    document.title = copy.meta.title;
    setMeta('meta[name="description"]', copy.meta.description);
    setMeta('meta[property="og:title"]', copy.meta.ogTitle);
    setMeta('meta[property="og:description"]', copy.meta.ogDescription);
    setMeta('meta[property="og:locale"]', ogLocale[language]);
  }

  document.documentElement.lang = htmlLang[language];
  languageButtons.forEach((button) => {
    const isActive = button.dataset.lang === language;
    button.setAttribute("aria-pressed", String(isActive));
    button.setAttribute("aria-current", isActive ? "true" : "false");
  });
  languageStatus.textContent = copy.a11y.languageChanged;
  safeStorage.set("portfolio-language", language);

  const url = new URL(window.location.href);
  if (language === "en") url.searchParams.delete("lang");
  else url.searchParams.set("lang", language);
  window.history.replaceState(window.history.state, "", url);
  refreshLightbox();
}

async function loadLanguage(language) {
  if (!supportedLanguages.has(language)) language = "en";
  languageButtons.forEach((button) => { button.disabled = true; });
  try {
    const copy = await getLanguage(language);
    applyLanguage(copy, language);
  } catch (error) {
    languageStatus.textContent = "Language content could not be loaded.";
    console.error(error);
  } finally {
    languageButtons.forEach((button) => { button.disabled = false; });
  }
}

languageButtons.forEach((button) => {
  button.addEventListener("click", () => loadLanguage(button.dataset.lang));
});

const menuButton = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#site-nav");
const closeMenu = () => {
  menuButton.setAttribute("aria-expanded", "false");
  navigation.classList.remove("is-open");
};
menuButton.addEventListener("click", () => {
  const isOpen = menuButton.getAttribute("aria-expanded") === "true";
  menuButton.setAttribute("aria-expanded", String(!isOpen));
  navigation.classList.toggle("is-open", !isOpen);
});
navigation.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && navigation.classList.contains("is-open")) {
    closeMenu();
    menuButton.focus();
  }
});

document.querySelector("#year").textContent = new Date().getFullYear();

let dialogTrigger = null;
function openCase(button) {
  const dialog = document.getElementById(button.dataset.dialog);
  if (!dialog) return;
  dialogTrigger = button;
  document.body.classList.add("dialog-open");
  dialog.showModal();
  dialog.scrollTop = 0;
}

document.querySelectorAll("[data-dialog]").forEach((button) => {
  button.addEventListener("click", () => openCase(button));
});
// The cover image is a larger click target; the card button stays the keyboard entry point.
document.querySelectorAll(".project-card").forEach((card) => {
  const image = card.querySelector(":scope > img");
  const button = card.querySelector("[data-dialog]");
  if (image && button) image.addEventListener("click", () => openCase(button));
});

document.querySelectorAll(".case-dialog").forEach((dialog) => {
  dialog.querySelector("[data-close-dialog]")?.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    document.body.classList.remove("dialog-open");
    dialogTrigger?.focus();
    dialogTrigger = null;
  });
});

const lightbox = document.querySelector("#lightbox");
const lightboxImage = document.querySelector("#lightbox-image");
const lightboxCaption = document.querySelector("#lightbox-caption");
const lightboxCount = document.querySelector("#lightbox-count");
let galleryItems = [];
let galleryIndex = 0;
let zoomTrigger = null;

function refreshLightbox() {
  if (!lightbox?.open || !galleryItems.length) return;
  const figure = galleryItems[galleryIndex].closest("figure");
  const image = figure.querySelector("img");
  lightboxImage.src = image.getAttribute("src");
  lightboxImage.alt = image.getAttribute("alt");
  lightboxCaption.textContent = figure.querySelector("figcaption")?.textContent ?? "";
  lightboxCount.textContent = `${galleryIndex + 1} / ${galleryItems.length}`;
}

function showImage(index) {
  galleryIndex = (index + galleryItems.length) % galleryItems.length;
  refreshLightbox();
}

document.querySelectorAll("[data-zoom]").forEach((button) => {
  button.addEventListener("click", () => {
    galleryItems = [...button.closest(".case-gallery").querySelectorAll("[data-zoom]")];
    zoomTrigger = button;
    lightbox.showModal();
    showImage(galleryItems.indexOf(button));
  });
});
lightbox?.querySelectorAll("[data-lightbox-step]").forEach((button) => {
  button.addEventListener("click", () => showImage(galleryIndex + Number(button.dataset.lightboxStep)));
});
lightbox?.querySelector("[data-close-lightbox]")?.addEventListener("click", () => lightbox.close());
lightbox?.addEventListener("click", (event) => {
  if (event.target === lightbox) lightbox.close();
});
lightbox?.addEventListener("keydown", (event) => {
  if (event.key === "ArrowRight") showImage(galleryIndex + 1);
  if (event.key === "ArrowLeft") showImage(galleryIndex - 1);
});
lightbox?.addEventListener("close", () => {
  zoomTrigger?.focus();
  zoomTrigger = null;
});

const requestedLanguage = new URLSearchParams(window.location.search).get("lang");
const storedLanguage = safeStorage.get("portfolio-language");
loadLanguage(supportedLanguages.has(requestedLanguage) ? requestedLanguage : storedLanguage || "en");
