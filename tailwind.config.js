@import "tailwindcss";
@custom-variant dark (&:where(.dark, .dark *));
@source "../../templates";

@font-face {
  font-family: tehran;
  font-style: normal;
  font-weight: 200 700;
  font-display: swap;
  src: url("/static/css/teh.woff2") format("woff2");
}
@font-face {
  font-family: pixel;
  font-style: normal;
  font-weight: 200 700;
  font-display: swap;
  src: url("/static/css/pixel.woff2") format("woff2");
}
@font-face {
  font-family: kasra;
  font-style: normal;
  font-weight: 200 700;
  font-display: swap;
  src: url("/static/css/kasra.woff2") format("woff2");
}

@theme {
  --font-tehran: "tehran", sans-serif;
  --font-pixel: "pixel", sans-serif;
  --font-kasra: "kasra", sans-serif;
}