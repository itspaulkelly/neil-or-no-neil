// ============================================================
//  NEIL OR NO NEIL — game setup. Edit this file; no coding needed.
// ============================================================
//
// POOL MODE (recommended)
//   1. Put photos/videos of Neil in   media/neil/
//      Put "No Neil" decoys (optional) in media/noneil/
//   2. Run:  python3 build-media-list.py      (rewrites media-list.js)
//   3. Every new game draws a fresh random selection from those pools:
//        neilCount    = how many Neil boxes each game
//        noNeilCount  = how many No Neil boxes each game
//      (total boxes = neilCount + noNeilCount)
//   Pool bigger than the count? Each game uses a different random subset.
//   Pool smaller than the count? Spare boxes show a placeholder card.
//
// MANUAL MODE
//   Fill in "items" below instead and leave the media/ folders empty.

window.NEIL_CONFIG = {
  title: "Neil or No Neil",
  subtitle: "Neil's 50th Birthday Special",
  unit: "£",                  // what the values and Banker's offers are in, e.g. "£", "$", "pts"
  shuffle: true,              // randomise which box number holds what

  // ---- Pool mode ----
  neilCount: 14,
  noNeilCount: 8,

  // Optional captions, keyed by file path (shown on the reveal). Anything not listed has no caption.
  captions: {
    // "media/neil/beach-1998.jpg": "Beach Neil, 1998",
    "media/neil/neil-06.jpg": "Neil - as sculpted on Lynne's hen do",
    "media/noneil/carling.jpg": "A can of piss",
    "media/noneil/pub-dinosaur.jpg": "WTF? Neil does not remember this",
    "media/noneil/jack-daniels.jpg": "JD",
    "media/noneil/bronze-c-3po.jpg": "A very rare Lego Bronze C-3PO. But not Neil",
    "media/noneil/gentleman-jack.jpg": "Gentleman Jack",
    "media/noneil/darth-vader.jpg": "Darth Vader",
    "media/noneil/top-hat-guitarist.jpg": "Slash",
    "media/noneil/paper-lady.jpg": "James' fit lady",
    "media/noneil/black-and-white-band.jpg": "The Longcut",
    "media/noneil/stella-artois.jpg": "A can of Stella",
    "media/noneil/lego-r2-d2.jpg": "LEGO R2-D2",
    "media/noneil/shed-seven.jpg": "Shed Seven",
    "media/noneil/sarlacc-pit-monster.jpg": "Sarlacc Pit Monster",
  },

  // Captions for No Neil boxes that have no photo (picked at random)
  noNeilCaptions: [
    "A sad empty box", "Absolutely no Neil", "Not a Neil in sight", "Wrong box, mate",
    "Neil's evil twin", "Just a pigeon", "Where's Neil?", "Nope", "Try again",
    "Neil is on holiday", "Closest thing to Neil: a potato", "Neil's bad side",
    "Neil? Never heard of him", "Gone for a pint", "Neil's at the bar", "404: Neil not found",
  ],

  // ---- Manual mode (used only if no pool files are found) ----
  items: [
    { neil: true,  caption: "Neil, young and free" },
    { neil: true,  caption: "That haircut" },
    { neil: true,  caption: "Holiday Neil" },
    { neil: true,  caption: "Neil in action" },
    { neil: true,  caption: "Party Neil" },
    { neil: true,  caption: "Neil, mid-bite" },
    { neil: true,  caption: "Questionable fashion" },
    { neil: true,  caption: "Neil the legend" },
    { neil: false, caption: "A sad empty box" },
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

  // Banker lines (shown randomly with each offer)
  bankerLines: [
    "Neil's 50 — time to cash in?",
    "I'm feeling generous. Once.",
    "Don't be greedy, Neil's not getting any younger.",
    "My accountant says this is too much.",
    "Take it. Go on. Take it.",
    "Half a century of Neil... for this price?",
  ],
};
