# NEER — Network for Efficient and Equitable Resources

**A fisheries supply-chain coordination prototype for reducing post-harvest loss and improving visibility across Bangladesh’s fish value chain.**

NEER is designed around the practical handoffs that happen between fishers and farmers, collectors and traders, service providers, buyers, and operational teams. The prototype makes batch status, quantity changes, and support requests easier to follow in one place.

> **Repository status:** This repository currently contains the project documentation and license. The interactive presentation prototype is distributed separately as a static `deployment/index.html` package; cloning this repository alone does not download or run the prototype.

## Project overview

Fish can lose value and quality when collection, transport, ice, storage, and buyer handoffs are difficult to coordinate. Records may be fragmented, and quantity differences or quality concerns can be hard to trace across the chain.

NEER demonstrates a shared workflow for recording a batch, following its journey, coordinating support, and documenting what happens at each handoff. It is a frontend prototype for exploring these workflows; it is not a live fisheries operations service.

### Intended users and workflows

- **Fisher / Farmer:** register catch or harvest, view batches, and record handovers.
- **Collector / Trader:** review batches, coordinate transfers, and request help when a batch needs attention.
- **Service Provider:** review service requests and maintain a sample service profile.
- **Buyer / Wholesaler:** review incoming batches and record received, rejected, or downgraded quantities.
- **Community Agent:** demonstrate assisted registration and community support workflows.
- **Admin / Operations Manager:** review batches, handovers, requests, loss analytics, and sample account records.

## Technology stack

The separately distributed presentation prototype uses:

- **HTML5** for the page structure.
- **CSS3** for the visual system and responsive layouts.
- **Vanilla JavaScript** for navigation, validation, dialogs, workflow interactions, and sample-data updates.
- **Browser `localStorage`** for optional persistence of demonstration state on the current device.

The static demo has no package installation, build step, server-side code, or runtime JavaScript library dependency. Its interface code is packaged in the standalone HTML file. Google Fonts supplies DM Sans and Manrope; fish and farming photographs load from Wikimedia Commons and Pexels when an internet connection is available.

## Run the prototype

1. Obtain and extract the NEER deployment package supplied with the project. It contains `deployment/index.html`.
2. Open `deployment/index.html` in a modern browser.
3. For an optional local HTTP preview, run this from the project folder containing `deployment`:

   ```powershell
   python -m http.server 8000 --directory deployment
   ```

4. Visit <http://localhost:8000>.

The standalone package is not currently tracked in this GitHub repository, so the command above works only after the deployment package has been added to the same project folder.

## Prototype scope and limitations

Role switching and the workflows listed above run with fictional sample records and browser-side state. The demo includes batch registration, QR previews, batch splitting, handovers, quantity reconciliation, rescue requests, provider updates, buyer receipt actions, reports, and analytics views. Changes are demonstrations and may persist in `localStorage`; use the in-app reset option to restore sample state.

The prototype is **not connected to a backend**. It does not provide real authentication or access control, government/NID verification, GPS tracking, sensor data, live provider availability, freshness detection, a live call centre, payment processing, or real transactions. Do not enter real identity, contact, financial, or business-confidential information.

## AI tools and API disclosure

- **AI-assisted coding:** OpenAI Codex in ChatGPT desktop assisted with project review, frontend code authoring and refinement, troubleshooting, responsive UI updates, and documentation during this collaboration. The exact model/version is not recorded in the source package.
- **Other AI tools:** No other AI coding or image-generation tool is recorded for this collaboration. This statement does not cover tools used independently by other team members; add those tools and their purpose here if applicable.
- **AI in the running prototype:** There is no live generative-AI or model integration. Assistant-style guidance and risk/analytics displays are simulated with frontend logic and sample data. The demo makes no model API calls and includes no AI SDK, API key, or AI gateway.
- **Other APIs:** No application backend or third-party workflow API is connected. The browser loads fonts and photographs from Google Fonts, Wikimedia Commons, and Pexels; those asset requests require internet access.
- **Libraries:** The static deployment page has no runtime JavaScript library dependencies. No model SDK or third-party application SDK is included.

## License

See [`LICENSE`](./LICENSE) for the terms that apply to this repository. Check the source-page license and attribution requirements for each remote photograph before redistribution or public promotion.
