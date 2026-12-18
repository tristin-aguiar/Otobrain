"use client";

import { useEffect, useRef } from "react";
import { useRouter } from "next/navigation";

// Search field. Press / or Cmd/Ctrl+K anywhere to jump to it.
export default function SearchBox({ compact, defaultValue, autoFocus }: { compact?: boolean; defaultValue?: string; autoFocus?: boolean }) {
  const ref = useRef<HTMLInputElement>(null);
  const router = useRouter();
  useEffect(() => {
    if (!compact) return;
    const onKey = (e: KeyboardEvent) => {
      const typing = e.target instanceof HTMLElement && ["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName);
      if ((e.key === "k" && (e.metaKey || e.ctrlKey)) || (e.key === "/" && !typing)) {
        e.preventDefault();
        ref.current?.focus();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [compact]);
  return (
    <form
      role="search"
      className={"searchbox" + (compact ? " compact" : "")}
      onSubmit={(e) => {
        e.preventDefault();
        const q = ref.current?.value.trim() ?? "";
        router.push(q ? `/search?q=${encodeURIComponent(q)}` : "/search");
      }}
    >
      <svg width="16" height="16" viewBox="0 0 20 20" aria-hidden="true">
        <circle cx="9" cy="9" r="6" fill="none" stroke="currentColor" strokeWidth="1.8" />
        <path d="M13.5 13.5L17 17" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
      </svg>
      <input
        ref={ref}
        type="search"
        name="q"
        defaultValue={defaultValue}
        autoFocus={autoFocus}
        placeholder={compact ? "Search" : "Search guides, chapters, pathology…"}
        aria-label="Search Otobrain"
        enterKeyHint="search"
      />
      {compact && <kbd className="kbd" aria-hidden="true">⌘K</kbd>}
    </form>
  );
}
