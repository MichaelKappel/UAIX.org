(function () {
  if (window.uaixAuthorityNavigationReady) {
    return;
  }

  window.uaixAuthorityNavigationReady = true;

  function onReady(callback) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", callback, { once: true });
      return;
    }

    callback();
  }

  function fallbackCopyText(text) {
    const field = document.createElement("textarea");

    field.value = text;
    field.setAttribute("readonly", "readonly");
    field.className = "uaix-clipboard-fallback";

    document.body.appendChild(field);
    field.select();
    field.setSelectionRange(0, field.value.length);

    try {
      document.execCommand("copy");
    } finally {
      document.body.removeChild(field);
    }
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }

    return new Promise(function (resolve, reject) {
      try {
        fallbackCopyText(text);
        resolve();
      } catch (error) {
        reject(error);
      }
    });
  }

  function getCopyTargetText(targetId) {
    const target = document.getElementById(targetId);

    if (!target) {
      return "";
    }

    if (target.tagName === "INPUT" || target.tagName === "TEXTAREA") {
      return target.value || "";
    }

    return target.textContent || target.innerText || "";
  }

  function flashButtonLabel(button, nextLabel) {
    const originalLabel = button.dataset.originalLabel || button.textContent;
    const resetTimer = Number(button.dataset.resetTimer || 0);

    button.dataset.originalLabel = originalLabel;

    if (resetTimer) {
      window.clearTimeout(resetTimer);
    }

    button.textContent = nextLabel;
    button.dataset.resetTimer = String(
      window.setTimeout(function () {
        button.textContent = originalLabel;
        button.removeAttribute("data-copy-state");
        delete button.dataset.resetTimer;
      }, 1600)
    );
  }

  function initCopyButtons() {
    document.addEventListener("click", function (event) {
      const button = event.target.closest(".uaix-copy-button[data-copy-target]");
      let copiedLabel = "";

      if (!button) {
        return;
      }

      copiedLabel = button.getAttribute("data-copied-label") || "Copied";
      const text = getCopyTargetText(button.getAttribute("data-copy-target"));

      if (!text) {
        flashButtonLabel(button, "Unavailable");
        return;
      }

      copyText(text)
        .then(function () {
          button.setAttribute("data-copy-state", "copied");
          flashButtonLabel(button, copiedLabel);
        })
        .catch(function () {
          flashButtonLabel(button, "Copy failed");
        });
    });
  }

  function initLocaleSwitcher() {
    const switcher = document.querySelector("[data-locale-switcher]");
    if (!switcher) {
      return;
    }

    switcher.addEventListener("change", function () {
      if (!switcher.value) {
        return;
      }
      const target = new URL(switcher.value, window.location.href);
      if (target.origin !== window.location.origin) {
        return;
      }
      target.search = window.location.search;
      target.hash = window.location.hash;
      window.location.assign(target.href);
    });
  }

  function initSearchForms() {
    document.addEventListener("submit", function (event) {
      const form = event.target;
      let base;
      let target;

      if (
        !form ||
        !form.classList ||
        !form.classList.contains("search-form") ||
        !form.getAttribute("data-search-base")
      ) {
        return;
      }

      const field = form.querySelector("[name=s]");

      if (!field) {
        return;
      }

      const query = String(field.value || "").trim();

      if (!query) {
        event.preventDefault();
        field.focus();
        return;
      }

      event.preventDefault();

      base = form.getAttribute("data-search-base") || "/";
      base = base.replace(/\/?$/, "/");
      const surface = form.getAttribute("data-search-surface") || "";
      target = base + encodeURIComponent(query).replace(/%20/g, "+") + "/";

      if (surface) {
        target += "?surface=" + encodeURIComponent(surface);
      }

      window.location.assign(target);
    });
  }

  function initPrimaryMenu() {
    const nav = document.getElementById("site-navigation");
    const toggle = document.querySelector(".menu-toggle");
    const mobileMedia = window.matchMedia("(max-width: 920px)");
    const openLabel =
      toggle && toggle.getAttribute("data-open-label")
        ? toggle.getAttribute("data-open-label")
        : "Menu";
    const closeLabel =
      toggle && toggle.getAttribute("data-close-label")
        ? toggle.getAttribute("data-close-label")
        : "Close Menu";

    if (!nav || !toggle) {
      return;
    }

    function setOpen(isOpen) {
      nav.classList.toggle("is-open", isOpen);
      toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
      toggle.textContent = isOpen ? closeLabel : openLabel;
      document.body.classList.toggle("has-open-menu", isOpen);
    }

    function closeMenu() {
      setOpen(false);
    }

    function findDirectChildWithClass(item, className) {
      let index;

      for (index = 0; index < item.children.length; index += 1) {
        if (item.children[index].classList.contains(className)) {
          return item.children[index];
        }
      }

      return null;
    }

    function findDirectLink(item) {
      let index;

      for (index = 0; index < item.children.length; index += 1) {
        if (item.children[index].tagName === "A") {
          return item.children[index];
        }
      }

      return null;
    }

    function setSubmenuOpen(item, isOpen) {
      const trigger = findDirectLink(item);

      item.classList.toggle("is-submenu-open", isOpen);

      if (trigger) {
        trigger.setAttribute("aria-expanded", isOpen ? "true" : "false");
      }
    }

    function closeDesktopSubmenus(exceptItem) {
      nav.querySelectorAll(".menu-item-has-children.is-submenu-open").forEach(function (item) {
        if (item !== exceptItem) {
          setSubmenuOpen(item, false);
        }
      });
    }

    function initDesktopSubmenus() {
      nav.querySelectorAll(".menu-item-has-children").forEach(function (item) {
        const submenu = findDirectChildWithClass(item, "sub-menu");
        const trigger = findDirectLink(item);
        let closeTimer = 0;

        if (!submenu || !trigger) {
          return;
        }

        trigger.setAttribute("aria-haspopup", "true");
        trigger.setAttribute("aria-expanded", "false");

        function clearCloseTimer() {
          if (closeTimer) {
            window.clearTimeout(closeTimer);
            closeTimer = 0;
          }
        }

        function openSubmenu() {
          if (mobileMedia.matches) {
            return;
          }

          clearCloseTimer();
          closeDesktopSubmenus(item);
          setSubmenuOpen(item, true);
        }

        function shouldStayOpen() {
          try {
            if (item.matches(":hover")) {
              return true;
            }
          } catch (error) {
            // Older engines can ignore the hover check and rely on focus state.
          }

          return item.contains(document.activeElement);
        }

        function scheduleClose() {
          clearCloseTimer();

          closeTimer = window.setTimeout(function () {
            closeTimer = 0;

            if (!shouldStayOpen()) {
              setSubmenuOpen(item, false);
            }
          }, 260);
        }

        item.addEventListener("pointerenter", openSubmenu);
        item.addEventListener("pointerleave", scheduleClose);
        item.addEventListener("focusin", openSubmenu);
        item.addEventListener("focusout", function () {
          window.setTimeout(function () {
            if (!item.contains(document.activeElement)) {
              scheduleClose();
            }
          }, 0);
        });
      });
    }

    initDesktopSubmenus();

    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        if (mobileMedia.matches) {
          closeMenu();
        }
      });
    });

    document.addEventListener("click", function (event) {
      if (
        mobileMedia.matches &&
        toggle.getAttribute("aria-expanded") === "true" &&
        !nav.contains(event.target) &&
        !toggle.contains(event.target)
      ) {
        closeMenu();
      } else if (!mobileMedia.matches && !nav.contains(event.target)) {
        closeDesktopSubmenus();
      }
    });

    document.addEventListener("keydown", function (event) {
      let openSubmenu;
      let trigger;

      if (event.key === "Escape") {
        openSubmenu = nav.querySelector(".menu-item-has-children.is-submenu-open");

        if (!mobileMedia.matches && openSubmenu) {
          trigger = findDirectLink(openSubmenu);
          closeDesktopSubmenus();

          if (trigger) {
            trigger.focus();
          }
        } else if (toggle.getAttribute("aria-expanded") === "true") {
          closeMenu();
          toggle.focus();
        }
      }
    });

    function handleViewportChange(event) {
      if (event.matches) {
        closeDesktopSubmenus();
      } else {
        closeMenu();
      }
    }

    if (typeof mobileMedia.addEventListener === "function") {
      mobileMedia.addEventListener("change", handleViewportChange);
    } else if (typeof mobileMedia.addListener === "function") {
      mobileMedia.addListener(handleViewportChange);
    }
  }

  function initPinnedBrandRow() {
    const body = document.body;
    const utilityRow = document.querySelector(".site-header__utility");
    const mainRow = document.querySelector(".site-header__main");
    const sentinel = document.querySelector(".site-header__main-sentinel");
    let ticking = false;
    let observer;

    if (!body || !utilityRow || !mainRow || !sentinel) {
      return;
    }

    function getAdminOffset() {
      const offset = parseFloat(
        window.getComputedStyle(body).getPropertyValue("--uaix-admin-offset")
      );

      return isNaN(offset) ? 0 : offset;
    }

    function updatePinnedState() {
      const adminOffset = getAdminOffset();
      const shouldPin =
        window.scrollY > 0 && utilityRow.getBoundingClientRect().bottom <= adminOffset;

      ticking = false;
      body.classList.toggle("has-pinned-brand-row", shouldPin);
      mainRow.classList.toggle("is-pinned", shouldPin);
      sentinel.classList.toggle("is-active", shouldPin);
    }

    function requestUpdate() {
      if (ticking) {
        return;
      }

      ticking = true;
      window.requestAnimationFrame(updatePinnedState);
    }

    requestUpdate();

    window.addEventListener("scroll", requestUpdate, { passive: true });
    window.addEventListener("resize", requestUpdate);

    if (typeof window.ResizeObserver === "function") {
      observer = new window.ResizeObserver(requestUpdate);
      observer.observe(utilityRow);
      observer.observe(mainRow);
    }
  }

  onReady(function () {
    initCopyButtons();
    initSearchForms();
    initLocaleSwitcher();
    initPrimaryMenu();
    initPinnedBrandRow();
  });
})();

// Authored module, bundled into the deferred native navigation asset by the importer.
(() => {
  document.querySelectorAll('[data-uaix-explainer]').forEach((section) => {
    const button = section.querySelector('[data-load-explainer]');
    const player = section.querySelector('[data-explainer-player]');
    if (!(button instanceof HTMLButtonElement) || !(player instanceof HTMLElement)) return;

    button.hidden = false;
    button.addEventListener('click', () => {
      if (player.querySelector('iframe')) return;
      const source = new URL('https://www.youtube-nocookie.com/embed/Ecgfx2GwxTA');
      const language = button.dataset.playerLanguage;
      const captions = button.dataset.captionLanguage;
      if (['en', 'fr', 'es', 'zh-CN'].includes(language)) source.searchParams.set('hl', language);
      if (['en', 'fr', 'es', 'zh-Hans'].includes(captions))
        source.searchParams.set('cc_lang_pref', captions);
      source.searchParams.set('autoplay', '0');
      source.searchParams.set('playsinline', '1');
      source.searchParams.set('rel', '0');
      const frame = document.createElement('iframe');
      frame.src = source.href;
      frame.title = button.dataset.playerTitle || 'UAIX Explained — YouTube video';
      frame.width = '640';
      frame.height = '360';
      frame.allow = 'encrypted-media; fullscreen; picture-in-picture';
      frame.allowFullscreen = true;
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      player.replaceChildren(frame);
      frame.focus();
    });
  });
})();
