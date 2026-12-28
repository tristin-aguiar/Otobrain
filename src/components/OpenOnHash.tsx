"use client";

import { useEffect } from "react";

// Opens the closed <details> that holds the element a #hash points to (for
// example a citation link to #src-3), then scrolls to it.
export default function OpenOnHash({ prefix }: { prefix: string }) {
  useEffect(() => {
    const open = () => {
      const id = decodeURIComponent(window.location.hash.slice(1));
      if (!id.startsWith(prefix)) return;
      const el = document.getElementById(id);
      const d = el?.closest("details");
      if (d && !d.open) d.open = true;
      el?.scrollIntoView({ block: "center", behavior: "smooth" });
    };
    open();
    window.addEventListener("hashchange", open);
    return () => window.removeEventListener("hashchange", open);
  }, [prefix]);
  return null;
}
