/*
===============================================================================
 web/js/icons.js  -  every icon in Kiro
===============================================================================

 Each icon is the inside of an SVG drawing on a 24 x 24 grid: x goes from 0
 (left) to 24 (right), y from 0 (top) to 24 (bottom). The AppIcon component
 (components/AppIcon.js) wraps one in <svg viewBox="0 0 24 24">, and
 styles.css draws it as 2px rounded lines in the current text color, so an
 icon takes the color of whatever it sits in.

 Quick guide to the shapes:
     <path d="M x y ...">   a line drawing. M = move to, L/l = line to,
                            H/h, V/v = horizontal/vertical line, A/a = arc,
                            C/c, S/s = curves, z = close the shape.
                            Capitals use grid positions; lowercase ones
                            move from the previous point.
     <circle cx cy r>       a circle: center x, center y, radius
     <rect x y width height rx>   a rectangle; rx rounds its corners

 METRIC_ICONS are offered in the metric editor's icon picker, in this
 order. Their names are saved in the database (trackers.icon), so don't
 rename or remove one that a metric uses. UI_ICONS are the app's own
 buttons and menus.
===============================================================================
*/

export const METRIC_ICONS = {
    "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
    "star": '<path d="M12 3l2.8 5.8 6.2.8-4.5 4.4 1.1 6.2L12 17.3l-5.6 2.9 1.1-6.2L3 9.6l6.2-.8z"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "flame": '<path d="M12 22a7 7 0 0 0 7-7c0-3-1.5-5.5-4-8 0 3-1.5 4.5-3 5 .5-3.5-.5-7-3-10 0 4-4 6.5-4 13a7 7 0 0 0 7 7z"/>',
    "clock": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M10 2h4"/>',
    "dumbbell": '<path d="M6 7v10M3 9.5v5M18 7v10M21 9.5v5M6 12h12"/>',
    "pulse": '<path d="M3 12h4l3-8 4 16 3-8h4"/>',
    "waves": '<path d="M2 10c1.7 0 2.3-3 4-3s2.3 3 4 3 2.3-3 4-3 2.3 3 4 3 2.3-3 4-3"/><path d="M2 17c1.7 0 2.3-3 4-3s2.3 3 4 3 2.3-3 4-3 2.3 3 4 3 2.3-3 4-3"/>',
    "bike": '<circle cx="6" cy="16" r="3.5"/><circle cx="18" cy="16" r="3.5"/><path d="M6 16l4-7 2 7zM10 9h6l2 7M12 16l4-7M9 7h3M16 9l-1-3h2"/>',
    "steps": '<path d="M4 20h4v-4h4v-4h4V8h4"/>',
    "scale": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M7 12a5 5 0 0 1 10 0M12 12l2.5-3"/>',
    "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    "moon": '<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4 7 7 0 0 0 20 14.5z"/>',
    "droplet": '<path d="M12 3c3.5 4.5 6 7.5 6 11a6 6 0 0 1-12 0c0-3.5 2.5-6.5 6-11z"/>',
    "pill": '<rect x="3" y="9" width="18" height="6" rx="3" transform="rotate(-45 12 12)"/><path d="M10 10l4 4"/>',
    "smile": '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 9.5h.01M15 9.5h.01"/>',
    "apple": '<path d="M12 7c-1.5-1-5-1.5-6.5 1.5S5 16 8 19c1.5 1.5 2.5 1 4 .5 1.5.5 2.5 1 4-.5 3-3 3.5-8 2.5-10.5S13.5 6 12 7z"/><path d="M12 7c0-2 1-3.5 3-4"/>',
    "leaf": '<path d="M5 20C5 11 10 5 20 4c0 10-6 15-15 16zM5 20l7-7"/>',
    "coffee": '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM17 11h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/>',
    "glass": '<path d="M8 3h8l-.5 6a3.5 3.5 0 0 1-7 0zM12 12.5V20M8 21h8"/>',
    "book": '<path d="M12 6c-2-1.5-5-2-8-2v14c3 0 6 .5 8 2 2-1.5 5-2 8-2V4c-3 0-6 .5-8 2zM12 6v14"/>',
    "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "pen": '<path d="M4 20l1-5L16 4l4 4L9 19zM13.5 6.5l4 4"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
    "dollar": '<path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "mountain": '<path d="M3 20l6.5-11 4 6.5 2.5-4L21 20z"/><path d="M9.5 9l1.8 3"/>',
    "lotus": '<path d="M12 20c-4 0-8-2.5-9-6 2.5-.5 5 0 7 1.5M12 20c4 0 8-2.5 9-6-2.5-.5-5 0-7 1.5M12 20c-2-2-3-4.5-3-7.5S10.5 6 12 4c1.5 2 3 5.5 3 8.5s-1 5.5-3 7.5z"/>',
    "bed": '<path d="M3 18V6M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="2"/>',
    "cigarette": '<path d="M3 14h14v3H3zM20 14v3M17 10c0-2 2-2 2-4M20 10c0-2 2-2 2-4"/>',
    "tooth": '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7S6 21 8 21c1.5 0 1.5-5 4-5s2.5 5 4 5c2 0 2.5-4 3-6.5s2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
};

export const UI_ICONS = {
    "today": '<rect x="3" y="4" width="18" height="17" rx="3"/><path d="M3 9h18M8 2v4M16 2v4"/><circle cx="12" cy="15" r="2"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
    "upload": '<path d="M12 15V3M7 8l5-5 5 5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>',
    "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "chevron-left": '<path d="M15 5l-7 7 7 7"/>',
    "chevron-right": '<path d="M9 5l7 7-7 7"/>',
    "chevron-up": '<path d="M5 15l7-7 7 7"/>',
    "chevron-down": '<path d="M5 9l7 7 7-7"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "minus": '<path d="M5 12h14"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v6M14 11v6"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "hash": '<path d="M9 3L7 21M17 3l-2 18M4 8h17M3 16h17"/>',
    "file": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
};

/** Every icon by name; an unknown name falls back to "check". */
export const ICONS = { ...METRIC_ICONS, ...UI_ICONS };
