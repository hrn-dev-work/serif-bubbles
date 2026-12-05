# Context

Single-file browser tool. Open `index.html`. No server, no account, no environment secrets.

It draws speech-bubble PNGs for note articles. The right speaker is fixed as 春之助 (white, green border). The left speaker defaults to メェ助 (cream, gold border) and that display name can be changed. Stored values and browser form restore cannot replace 春之助. Width is 800px. Dialogue text is 30px. One speech is at most 80 characters including newlines; bulk paste keeps continuation lines as newlines.

Icons, lines, and export preferences stay in `localStorage`. A failed write still leaves the in-memory session usable. The page must not send the script or icons anywhere (`connect-src 'none'`).

Human docs: `README.md` (Japanese), `README.en.md`, `docs/ja/`, `docs/en/`.

Security notes: `docs/agents/security.md`.
