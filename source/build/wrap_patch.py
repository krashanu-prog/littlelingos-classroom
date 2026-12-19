# Long unbroken titles (for example a pasted file name) no longer push a library card off the side of the screen.
R('.libcard{background:var(--card);border:2px solid var(--line);border-radius:22px;padding:16px;display:flex;flex-direction:column;gap:10px}',
  '.libcard{background:var(--card);border:2px solid var(--line);border-radius:22px;padding:16px;display:flex;flex-direction:column;gap:10px;min-width:0}.libcard .grow{min-width:0;overflow-wrap:anywhere}')
