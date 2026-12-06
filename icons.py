"""
===============================================================================
 icons.py  -  the icons you can pick for a metric
===============================================================================

 Each icon is the inside of an SVG drawing on a 24 x 24 grid: x goes from 0
 (left) to 24 (right) and y from 0 (top) to 24 (bottom). The page wraps each
 one in

     <svg class="icon" viewBox="0 0 24 24"> ...the markup below... </svg>

 and kiro.css draws them as 2px rounded lines in the current text color, so
 an icon takes on whatever color the box around it uses.

 Quick guide to the SVG shapes used here:
     <path d="M x y ...">     a line drawing. M = move to, L/l = line to,
                              H/h and V/v = horizontal/vertical line,
                              A/a = arc, C/c and S/s = curves, z = close.
                              Capital letters use grid positions; lowercase
                              ones move relative to the previous point.
     <circle cx cy r>         a circle: center x, center y, radius
     <rect x y width height rx>   a rectangle; rx rounds its corners

 To add an icon: add a "name": '...' line below. It appears in the Metrics
 menu's icon picker automatically. Names are saved in the database, so
 don't rename or remove an icon that a metric is using.

 Used by app.py (passed to the page) and server.py (checks a picked icon
 name is real).
===============================================================================
"""

ICONS = {
    # ---- general ----
    "check":    '<path d="M5 12.5l4.5 4.5L19 7"/>',
    "star":     '<path d="M12 3l2.8 5.8 6.2.8-4.5 4.4 1.1 6.2L12 17.3l-5.6 2.9 1.1-6.2L3 9.6l6.2-.8z"/>',
    "target":   '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "flame":    '<path d="M12 22a7 7 0 0 0 7-7c0-3-1.5-5.5-4-8 0 3-1.5 4.5-3 5 .5-3.5-.5-7-3-10 0 4-4 6.5-4 13a7 7 0 0 0 7 7z"/>',
    "clock":    '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M10 2h4"/>',

    # ---- exercise ----
    "dumbbell": '<path d="M6 7v10M3 9.5v5M18 7v10M21 9.5v5M6 12h12"/>',
    "pulse":    '<path d="M3 12h4l3-8 4 16 3-8h4"/>',
    "waves":    '<path d="M2 10c1.7 0 2.3-3 4-3s2.3 3 4 3 2.3-3 4-3 2.3 3 4 3 2.3-3 4-3"/>'
                '<path d="M2 17c1.7 0 2.3-3 4-3s2.3 3 4 3 2.3-3 4-3 2.3 3 4 3 2.3-3 4-3"/>',
    "bike":     '<circle cx="6" cy="16" r="3.5"/><circle cx="18" cy="16" r="3.5"/>'
                '<path d="M6 16l4-7 2 7zM10 9h6l2 7M12 16l4-7M9 7h3M16 9l-1-3h2"/>',
    "steps":    '<path d="M4 20h4v-4h4v-4h4V8h4"/>',

    # ---- body and health ----
    "scale":    '<rect x="3" y="3" width="18" height="18" rx="4"/>'
                '<path d="M7 12a5 5 0 0 1 10 0M12 12l2.5-3"/>',
    "heart":    '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    "moon":     '<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4 7 7 0 0 0 20 14.5z"/>',
    "droplet":  '<path d="M12 3c3.5 4.5 6 7.5 6 11a6 6 0 0 1-12 0c0-3.5 2.5-6.5 6-11z"/>',
    "pill":     '<rect x="3" y="9" width="18" height="6" rx="3" transform="rotate(-45 12 12)"/>'
                '<path d="M10 10l4 4"/>',
    "smile":    '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 9.5h.01M15 9.5h.01"/>',

    # ---- food and drink ----
    "apple":    '<path d="M12 7c-1.5-1-5-1.5-6.5 1.5S5 16 8 19c1.5 1.5 2.5 1 4 .5 1.5.5 2.5 1 4-.5 '
                '3-3 3.5-8 2.5-10.5S13.5 6 12 7z"/><path d="M12 7c0-2 1-3.5 3-4"/>',
    "leaf":     '<path d="M5 20C5 11 10 5 20 4c0 10-6 15-15 16zM5 20l7-7"/>',
    "coffee":   '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM17 11h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/>',
    "glass":    '<path d="M8 3h8l-.5 6a3.5 3.5 0 0 1-7 0zM12 12.5V20M8 21h8"/>',

    # ---- mind, work and life ----
    "book":     '<path d="M12 6c-2-1.5-5-2-8-2v14c3 0 6 .5 8 2 2-1.5 5-2 8-2V4c-3 0-6 .5-8 2zM12 6v14"/>',
    "bulb":     '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "pen":      '<path d="M4 20l1-5L16 4l4 4L9 19zM13.5 6.5l4 4"/>',
    "code":     '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "music":    '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "phone":    '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
    "dollar":   '<path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "sun":      '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4'
                'M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
}

# The icon a metric gets when none was picked.
DEFAULT_ICON = "check"
