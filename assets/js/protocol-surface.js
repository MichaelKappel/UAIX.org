(function () {
  if (window.uaiProtocolSurfaceReady) {
    return;
  }

  window.uaiProtocolSurfaceReady = true;

  function activateTab(tabset, targetId, moveFocus) {
    const tabs = tabset.querySelectorAll("[data-language-tab]");
    const panels = tabset.querySelectorAll("[data-language-panel]");

    tabs.forEach(function (tab) {
      const isActive = tab.getAttribute("data-language-target") === targetId;

      tab.classList.toggle("is-active", isActive);
      tab.setAttribute("aria-selected", isActive ? "true" : "false");
      tab.setAttribute("tabindex", isActive ? "0" : "-1");

      if (isActive && moveFocus) {
        tab.focus();
      }
    });

    panels.forEach(function (panel) {
      panel.hidden = panel.id !== targetId;
    });
  }

  document.querySelectorAll("[data-uai-tabset]").forEach(function (tabset) {
    const tabs = Array.prototype.slice.call(tabset.querySelectorAll("[data-language-tab]"));

    if (!tabs.length) {
      return;
    }

    tabs.forEach(function (tab, index) {
      tab.addEventListener("click", function () {
        activateTab(tabset, tab.getAttribute("data-language-target"), false);
      });

      tab.addEventListener("keydown", function (event) {
        let nextIndex;

        if (event.key === "ArrowRight" || event.key === "ArrowDown") {
          nextIndex = (index + 1) % tabs.length;
        } else if (event.key === "ArrowLeft" || event.key === "ArrowUp") {
          nextIndex = (index - 1 + tabs.length) % tabs.length;
        } else if (event.key === "Home") {
          nextIndex = 0;
        } else if (event.key === "End") {
          nextIndex = tabs.length - 1;
        } else {
          return;
        }

        event.preventDefault();
        activateTab(tabset, tabs[nextIndex].getAttribute("data-language-target"), true);
      });
    });

    activateTab(tabset, tabs[0].getAttribute("data-language-target"), false);
  });
})();
