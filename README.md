# Aangan Form

**A fictional Kolkata interior design studio and a working private room-brief generator.**

Aangan Form explores how an independent design practice could present its approach online without a generic template or a forced lead-capture funnel. The design is editorial, warm and restrained, with original vector room illustrations and a useful local planning workflow.

**[Open the live demo](https://aangan-form-demo.vercel.app/)** · Fictional design showcase · No lead transmission

## App preview

Original studio illustration, design study and private room brief. These are rendered by Chromium from the local app, with fictional example data.

![Actual desktop landing page with original room illustrations](docs/home.png)

| Design study | Private room brief | Mobile layout |
| --- | --- | --- |
| ![Project detail opened](docs/project.png) | ![Generated room planning brief](docs/brief.png) | ![Phone-width website](docs/mobile.png) |

## Who it is for and why it matters

- **Homeowners and renters** exploring room priorities before approaching a designer.
- **Independent design studios** looking for inspiration for a portfolio that combines editorial project presentation with a useful planning workflow.
- **Design and frontend developers** studying accessible, responsive interactions without a backend or lead-capture service.

A room brief helps clarify the use of a space, the available area, indicative budget and priorities before a conversation. The gallery gives a concrete starting point; the brief remains on the visitor's device and can be shared by choice.

## Design collection

- The slow morning room — living
- The writer's alcove — work
- The everyday kitchen — kitchen
- The returning home — entry

Filter the collection, open detailed design studies, and carry a room idea into the brief builder. All four projects are fictional, and the illustrations are original vector art, not photographs or client work.

## Brief workflow

Choose the project type, primary room, optional square footage, indicative INR budget and priorities. Add short notes, then generate a private local brief. Download the actual Markdown file or print/save as PDF using the browser's native print dialog. The form does not make an appointment, send an enquiry, create a quote, store data, or contact a client.

## Running the app

Node.js 20+ and Python 3. No production dependencies or credentials.

```sh
npm test
npm run build
npm start
```

Open http://localhost:8094. For static hosting, build and serve the `dist` directory. The supplied Vercel configuration specifies build output and security headers.

## Architecture

```mermaid
flowchart TD
    A[Visitor] --> B[Gallery and project dialogs]
    B --> C[Room brief form]
    C --> D[src/model.mjs validates input]
    D --> E[In-memory brief preview]
    E --> F[Markdown download]
    E --> G[Browser print or PDF]
    H[build.mjs] --> I[Static dist and assets]
    I --> J[Service worker caches app shell]
    J --> B
```

`src/app.mjs` renders the gallery, dialogs and export controls. `src/model.mjs` owns filtering, validation and Markdown formatting. `build.mjs` copies the site and creates the offline cache shell. No submitted brief leaves the browser.

Responsive layout and browser-native modal dialogues support keyboard navigation. The offline shell and images are cached after an initial online visit. The form is deliberately volatile and no notebook or lead is stored. Markdown output escapes potentially active markup. No backend or AI service is required.

## Quality & limits

18 automated model tests cover filter behavior, area limits, priority checks, budget choices, notes length and escaping. 29 real Chromium assertions pass with deployed-style security headers. A repeatable real browser test script is included (`tests/browser.py`). It checks filter/dialog actions, valid and invalid brief generation, a real Markdown download, PDF output, mobile layouts, menu navigation and offline use. Start `python tests/serve.py 8094` after building, then run `python tests/browser.py` with the CHROMIUM_PATH environment variable set to the actual executable. A one-page A4 example PDF is included in docs.

This is a technical and visual portfolio concept, not a real business or professional interior design service. No client, delivered project, booked enquiry, payment or guaranteed result is represented. The public static deployment is a personal, non-commercial showcase. Physical-device PWA installation is a separate verification step.
