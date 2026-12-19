// ============================================================
//  NEIL OR NO NEIL — game setup. Edit this file; no coding needed.
// ============================================================
//
// 1. Put your photos/videos in the "media" folder.
// 2. List one entry per box below.
//      neil:    true  = a Neil box (photo/video of Neil)
//               false = a "No Neil" box (decoy – anything that isn't Neil!)
//      media:   file in the media folder (jpg/png/gif/webp or mp4/webm/mov).
//               Leave out and a placeholder card is shown.
//      caption: text shown with the reveal and on the side board.
//      points:  (optional) value of the box. If you leave it out, points are
//               handed out automatically: Neil boxes get the BIG values,
//               No Neil boxes get the small ones.
// 3. Add or remove entries freely (8–26 boxes works best).

window.NEIL_CONFIG = {
  title: "Neil or No Neil",
  subtitle: "Neil's 50th Birthday Special",
  unit: "pts",                // what the banker's offers are in, e.g. "pts", "pints", "£"
  shuffle: true,              // randomise which box number holds what

  items: [
    // ---- Neil boxes ----
    { neil: true,  media: "media/neil-01.jpg", caption: "Neil, young and free" },
    { neil: true,  media: "media/neil-02.jpg", caption: "That haircut" },
    { neil: true,  media: "media/neil-03.jpg", caption: "Holiday Neil" },
    { neil: true,  media: "media/neil-04.mp4", caption: "Neil in action" },
    { neil: true,  media: "media/neil-05.jpg", caption: "Party Neil" },
    { neil: true,  media: "media/neil-06.jpg", caption: "Neil, mid-bite" },
    { neil: true,  media: "media/neil-07.jpg", caption: "Questionable fashion" },
    { neil: true,  media: "media/neil-08.jpg", caption: "Neil the legend" },
    // ---- No Neil boxes ----
    { neil: false, media: "media/noneil-01.jpg", caption: "A sad empty box" },
    { neil: false, caption: "Absolutely no Neil" },
    { neil: false, caption: "Not a Neil in sight" },
    { neil: false, caption: "Wrong box, mate" },
    { neil: false, caption: "Neil's evil twin" },
    { neil: false, caption: "Just a pigeon" },
    { neil: false, caption: "Where's Neil?" },
    { neil: false, caption: "Nope" },
    { neil: false, caption: "Try again" },
    { neil: false, caption: "Neil is on holiday" },
    { neil: false, caption: "Closest thing to Neil: a potato" },
    { neil: false, caption: "Neil's bad side" },
    { neil: false, caption: "Neil? Never heard of him" },
    { neil: false, caption: "Gone for a pint" },
  ],

  // Optional: custom banker lines (shown randomly with each offer)
  bankerLines: [
    "Neil's 50 — time to cash in?",
    "I'm feeling generous. Once.",
    "Don't be greedy, Neil's not getting any younger.",
    "My accountant says this is too much.",
    "Take it. Go on. Take it.",
    "Half a century of Neil... for this price?",
  ],
};
