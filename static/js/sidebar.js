(() => {
  "use strict";

  const items = Array.from(
    document.querySelectorAll('.sidebar .nav-item[href^="#"]')
  ).map(link => ({
    link,
    section: document.getElementById(
      link.getAttribute("href").slice(1)
    )
  })).filter(item => item.section);

  if (!items.length) return;

  function setActive(current) {
    items.forEach(item => {
      const active = item === current;

      item.link.classList.toggle("active", active);

      if (active) {
        item.link.setAttribute("aria-current", "location");
      } else {
        item.link.removeAttribute("aria-current");
      }
    });
  }

  function updateActive() {
    if (window.scrollY <= 5) {
      setActive(items[0]);
      return;
    }

    if (
      window.scrollY + window.innerHeight >=
      document.documentElement.scrollHeight - 5
    ) {
      setActive(items[items.length - 1]);
      return;
    }

    let current = items[0];

    for (const item of items) {
      if (item.section.getBoundingClientRect().top <= 100) {
        current = item;
      }
    }

    setActive(current);
  }

  let scheduled = false;

  function scheduleUpdate() {
    if (scheduled) return;
    scheduled = true;

    requestAnimationFrame(() => {
      updateActive();
      scheduled = false;
    });
  }

  items.forEach(item => {
    item.link.addEventListener("click", () => {
      setActive(item);
    });
  });

  window.addEventListener("scroll", scheduleUpdate, {
    passive: true
  });

  window.addEventListener("resize", scheduleUpdate);
  window.addEventListener("hashchange", scheduleUpdate);
  window.addEventListener("load", scheduleUpdate);
  window.addEventListener("pageshow", scheduleUpdate);

  const main = document.querySelector("main.main");

  if (window.ResizeObserver && main) {
    const observer = new ResizeObserver(scheduleUpdate);
    observer.observe(main);
  }

  scheduleUpdate();
})();
