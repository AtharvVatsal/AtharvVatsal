<a href="https://atharvvatsal.com"><img src="assets/viewfinder.svg" width="100%" alt="Atharv Vatsal, seen through a camera viewfinder. An object detector locks onto the name and labels it person, then ml_engineer, then photographer."></a>

I'm Atharv, a final-year Computer Science student at VIT Vellore, specialising in AI and machine learning. I build ML systems for inputs that weren't made for a model: police reports, flood maps, road scenes, a burst of near-identical portraits. I'm also a photographer, which is how I ended up writing software that decides which of my own photos are worth keeping.

[atharvvatsal.com](https://atharvvatsal.com) &nbsp;&nbsp; [All repositories](https://github.com/AtharvVatsal?tab=repositories)<br>
Jump to [selected work](#selected-work), [how I work](#how-i-work), [photographs](#behind-the-camera), [languages](#languages-and-tools) or [what I'm looking for](#what-im-looking-for).

## Selected work

Each project is three frames, read left to right: what goes in, what the model does, what comes out. Anything in amber was produced by a model.

<a href="https://github.com/AtharvVatsal/keeper.raw"><img src="assets/strip-keeper.svg" width="100%" alt="keeper.raw on three film frames. A burst of near-identical portraits goes in. The model finds the face, scores focus and checks for blinks. Out come the keepers, flagged K, with the rest rejected."></a>

**[keeper.raw](https://github.com/AtharvVatsal/keeper.raw)** culls a photo shoot so you don't have to. It groups bursts, finds faces, scores focus, catches blinks, and writes its decisions to XMP sidecars that Lightroom, darktable and Capture One can read. It runs entirely offline. Built in Rust (five crates) with Tauri v2, React and TypeScript, and ONNX Runtime.

<details>
<summary><b>How it decides</b></summary>
<br>

- **Bursts** are grouped by timestamp, then by perceptual hash.
- **Faces** come from YOLOv8-nano, running through ONNX Runtime.
- **Focus** is scored with the variance of the Laplacian.
- **Blinks** are caught with the eye aspect ratio from MediaPipe Face Mesh.
- **You still decide.** <kbd>K</kbd>, <kbd>U</kbd> and <kbd>X</kbd> override any call the model makes, and the loupe view zooms straight to the face.
- **Next:** aesthetic scoring with a NIMA-style model, and genres beyond portraits: landscapes, concerts, products.

Every threshold (burst grouping, hash similarity, blink EAR, face confidence) is a setting, not a constant.

</details>

<a href="https://github.com/AtharvVatsal/PHQReportStream"><img src="assets/strip-reportstream.svg" width="100%" alt="HP Police ReportStream on three film frames. An unstructured police report goes in. The model tags names, places and dates in the free text. Out comes a structured table of records."></a>

**[HP Police ReportStream](https://github.com/AtharvVatsal/PHQReportStream)** is a desktop tool that turns unstructured police reports into structured records. It's in use with Himachal Pradesh Police. Built with Python, DistilBERT, spaCy and Pandas.

<details>
<summary><b>What made it hard</b></summary>
<br>

Getting a language model to produce an output wasn't the interesting part. The reports were: inconsistent formats, details buried in free text, and the question of what a correct extraction even looks like before anyone downstream relies on it.

`data quality → extraction → reliability → downstream use`

</details>

<a href="https://github.com/AtharvVatsal/A.D.A.P.T."><img src="assets/strip-adapt.svg" width="100%" alt="A.D.A.P.T. on three film frames. A flood map with stranded points goes in. The planner draws a route through every point. When part of the route is blocked, it replans around the obstacle and the drone follows the new path."></a>

**[A.D.A.P.T.](https://github.com/AtharvVatsal/A.D.A.P.T.)** is an AI-powered drone system for flood relief, built around adaptive path tracking. It combines computer vision, flood prediction and TSP-based routing, and uses D* Lite to replan when the way ahead is blocked.

<details>
<summary><b>Spin a quadcopter</b></summary>
<br>

The project sits where geometry, perception, control and simulation meet, and a small software decision can have a very visible consequence. Below is a generic quad (not the A.D.A.P.T. airframe) that you can drag around.

```stl
solid quad
facet normal 0 0 -1 outer loop vertex -28 -20 0 vertex -28 20 0 vertex 28 20 0 endloop endfacet
facet normal 0 0 -1 outer loop vertex -28 -20 0 vertex 28 20 0 vertex 28 -20 0 endloop endfacet
facet normal 0 0 1 outer loop vertex -28 -20 14 vertex 28 -20 14 vertex 28 20 14 endloop endfacet
facet normal 0 0 1 outer loop vertex -28 -20 14 vertex 28 20 14 vertex -28 20 14 endloop endfacet
facet normal 0 -1 0 outer loop vertex -28 -20 0 vertex 28 -20 0 vertex 28 -20 14 endloop endfacet
facet normal 0 -1 0 outer loop vertex -28 -20 0 vertex 28 -20 14 vertex -28 -20 14 endloop endfacet
facet normal 0 1 0 outer loop vertex -28 20 0 vertex -28 20 14 vertex 28 20 14 endloop endfacet
facet normal 0 1 0 outer loop vertex -28 20 0 vertex 28 20 14 vertex 28 20 0 endloop endfacet
facet normal -1 0 0 outer loop vertex -28 -20 0 vertex -28 -20 14 vertex -28 20 14 endloop endfacet
facet normal -1 0 0 outer loop vertex -28 -20 0 vertex -28 20 14 vertex -28 20 0 endloop endfacet
facet normal 1 0 0 outer loop vertex 28 -20 0 vertex 28 20 0 vertex 28 20 14 endloop endfacet
facet normal 1 0 0 outer loop vertex 28 -20 0 vertex 28 20 14 vertex 28 -20 14 endloop endfacet
facet normal 0 0 -1 outer loop vertex -18 -13 14 vertex -18 13 14 vertex 18 13 14 endloop endfacet
facet normal 0 0 -1 outer loop vertex -18 -13 14 vertex 18 13 14 vertex 18 -13 14 endloop endfacet
facet normal 0 0 1 outer loop vertex -18 -13 19 vertex 18 -13 19 vertex 18 13 19 endloop endfacet
facet normal 0 0 1 outer loop vertex -18 -13 19 vertex 18 13 19 vertex -18 13 19 endloop endfacet
facet normal 0 -1 0 outer loop vertex -18 -13 14 vertex 18 -13 14 vertex 18 -13 19 endloop endfacet
facet normal 0 -1 0 outer loop vertex -18 -13 14 vertex 18 -13 19 vertex -18 -13 19 endloop endfacet
facet normal 0 1 0 outer loop vertex -18 13 14 vertex -18 13 19 vertex 18 13 19 endloop endfacet
facet normal 0 1 0 outer loop vertex -18 13 14 vertex 18 13 19 vertex 18 13 14 endloop endfacet
facet normal -1 0 0 outer loop vertex -18 -13 14 vertex -18 -13 19 vertex -18 13 19 endloop endfacet
facet normal -1 0 0 outer loop vertex -18 -13 14 vertex -18 13 19 vertex -18 13 14 endloop endfacet
facet normal 1 0 0 outer loop vertex 18 -13 14 vertex 18 13 14 vertex 18 13 19 endloop endfacet
facet normal 1 0 0 outer loop vertex 18 -13 14 vertex 18 13 19 vertex 18 -13 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex 23 -9 -10 vertex 23 9 -10 vertex 37 9 -10 endloop endfacet
facet normal 0 0 -1 outer loop vertex 23 -9 -10 vertex 37 9 -10 vertex 37 -9 -10 endloop endfacet
facet normal 0 0 1 outer loop vertex 23 -9 2 vertex 37 -9 2 vertex 37 9 2 endloop endfacet
facet normal 0 0 1 outer loop vertex 23 -9 2 vertex 37 9 2 vertex 23 9 2 endloop endfacet
facet normal 0 -1 0 outer loop vertex 23 -9 -10 vertex 37 -9 -10 vertex 37 -9 2 endloop endfacet
facet normal 0 -1 0 outer loop vertex 23 -9 -10 vertex 37 -9 2 vertex 23 -9 2 endloop endfacet
facet normal 0 1 0 outer loop vertex 23 9 -10 vertex 23 9 2 vertex 37 9 2 endloop endfacet
facet normal 0 1 0 outer loop vertex 23 9 -10 vertex 37 9 2 vertex 37 9 -10 endloop endfacet
facet normal -1 0 0 outer loop vertex 23 -9 -10 vertex 23 -9 2 vertex 23 9 2 endloop endfacet
facet normal -1 0 0 outer loop vertex 23 -9 -10 vertex 23 9 2 vertex 23 9 -10 endloop endfacet
facet normal 1 0 0 outer loop vertex 37 -9 -10 vertex 37 9 -10 vertex 37 9 2 endloop endfacet
facet normal 1 0 0 outer loop vertex 37 -9 -10 vertex 37 9 2 vertex 37 -9 2 endloop endfacet
facet normal 0 0 -1 outer loop vertex 11.7 5.3 4 vertex 5.3 11.7 4 vertex 76 82.4 4 endloop endfacet
facet normal 0 0 -1 outer loop vertex 11.7 5.3 4 vertex 76 82.4 4 vertex 82.4 76 4 endloop endfacet
facet normal 0 0 1 outer loop vertex 11.7 5.3 11 vertex 82.4 76 11 vertex 76 82.4 11 endloop endfacet
facet normal 0 -0 1 outer loop vertex 11.7 5.3 11 vertex 76 82.4 11 vertex 5.3 11.7 11 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex 11.7 5.3 4 vertex 82.4 76 4 vertex 82.4 76 11 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex 11.7 5.3 4 vertex 82.4 76 11 vertex 11.7 5.3 11 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex 5.3 11.7 4 vertex 5.3 11.7 11 vertex 76 82.4 11 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex 5.3 11.7 4 vertex 76 82.4 11 vertex 76 82.4 4 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex 11.7 5.3 4 vertex 11.7 5.3 11 vertex 5.3 11.7 11 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex 11.7 5.3 4 vertex 5.3 11.7 11 vertex 5.3 11.7 4 endloop endfacet
facet normal 0.707 0.707 0 outer loop vertex 82.4 76 4 vertex 76 82.4 4 vertex 76 82.4 11 endloop endfacet
facet normal 0.707 0.707 -0 outer loop vertex 82.4 76 4 vertex 76 82.4 11 vertex 82.4 76 11 endloop endfacet
facet normal 0.866 0.5 0 outer loop vertex 90.2 79.2 3 vertex 84.7 88.7 3 vertex 84.7 88.7 18 endloop endfacet
facet normal 0.866 0.5 -0 outer loop vertex 90.2 79.2 3 vertex 84.7 88.7 18 vertex 90.2 79.2 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 79.2 3 vertex 84.7 88.7 3 vertex 90.2 79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 79.2 18 vertex 90.2 79.2 18 vertex 84.7 88.7 18 endloop endfacet
facet normal 0 1 0 outer loop vertex 84.7 88.7 3 vertex 73.7 88.7 3 vertex 73.7 88.7 18 endloop endfacet
facet normal 0 1 -0 outer loop vertex 84.7 88.7 3 vertex 73.7 88.7 18 vertex 84.7 88.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 79.2 3 vertex 73.7 88.7 3 vertex 84.7 88.7 3 endloop endfacet
facet normal 0 -0 1 outer loop vertex 79.2 79.2 18 vertex 84.7 88.7 18 vertex 73.7 88.7 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex 73.7 88.7 3 vertex 68.2 79.2 3 vertex 68.2 79.2 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex 73.7 88.7 3 vertex 68.2 79.2 18 vertex 73.7 88.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 79.2 3 vertex 68.2 79.2 3 vertex 73.7 88.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 79.2 18 vertex 73.7 88.7 18 vertex 68.2 79.2 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex 68.2 79.2 3 vertex 73.7 69.7 3 vertex 73.7 69.7 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex 68.2 79.2 3 vertex 73.7 69.7 18 vertex 68.2 79.2 18 endloop endfacet
facet normal -0 0 -1 outer loop vertex 79.2 79.2 3 vertex 73.7 69.7 3 vertex 68.2 79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 79.2 18 vertex 68.2 79.2 18 vertex 73.7 69.7 18 endloop endfacet
facet normal -0 -1 0 outer loop vertex 73.7 69.7 3 vertex 84.7 69.7 3 vertex 84.7 69.7 18 endloop endfacet
facet normal -0 -1 0 outer loop vertex 73.7 69.7 3 vertex 84.7 69.7 18 vertex 73.7 69.7 18 endloop endfacet
facet normal 0 -0 -1 outer loop vertex 79.2 79.2 3 vertex 84.7 69.7 3 vertex 73.7 69.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 79.2 18 vertex 73.7 69.7 18 vertex 84.7 69.7 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex 84.7 69.7 3 vertex 90.2 79.2 3 vertex 90.2 79.2 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex 84.7 69.7 3 vertex 90.2 79.2 18 vertex 84.7 69.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 79.2 3 vertex 90.2 79.2 3 vertex 84.7 69.7 3 endloop endfacet
facet normal -0 0 1 outer loop vertex 79.2 79.2 18 vertex 84.7 69.7 18 vertex 90.2 79.2 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 65.9 42.4 19 vertex 59.5 45.3 19 vertex 92.5 116 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex 65.9 42.4 19 vertex 92.5 116 19 vertex 98.9 113.1 19 endloop endfacet
facet normal 0 0 1 outer loop vertex 65.9 42.4 20.6 vertex 98.9 113.1 20.6 vertex 92.5 116 20.6 endloop endfacet
facet normal 0 -0 1 outer loop vertex 65.9 42.4 20.6 vertex 92.5 116 20.6 vertex 59.5 45.3 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 65.9 42.4 19 vertex 98.9 113.1 19 vertex 98.9 113.1 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 65.9 42.4 19 vertex 98.9 113.1 20.6 vertex 65.9 42.4 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 59.5 45.3 19 vertex 59.5 45.3 20.6 vertex 92.5 116 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 59.5 45.3 19 vertex 92.5 116 20.6 vertex 92.5 116 19 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 65.9 42.4 19 vertex 65.9 42.4 20.6 vertex 59.5 45.3 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 65.9 42.4 19 vertex 59.5 45.3 20.6 vertex 59.5 45.3 19 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex 98.9 113.1 19 vertex 92.5 116 19 vertex 92.5 116 20.6 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex 98.9 113.1 19 vertex 92.5 116 20.6 vertex 98.9 113.1 20.6 endloop endfacet
facet normal -0 0 -1 outer loop vertex 116 65.9 19 vertex 113.1 59.5 19 vertex 42.4 92.5 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex 116 65.9 19 vertex 42.4 92.5 19 vertex 45.3 98.9 19 endloop endfacet
facet normal 0 0 1 outer loop vertex 116 65.9 20.6 vertex 45.3 98.9 20.6 vertex 42.4 92.5 20.6 endloop endfacet
facet normal 0 0 1 outer loop vertex 116 65.9 20.6 vertex 42.4 92.5 20.6 vertex 113.1 59.5 20.6 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex 116 65.9 19 vertex 45.3 98.9 19 vertex 45.3 98.9 20.6 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex 116 65.9 19 vertex 45.3 98.9 20.6 vertex 116 65.9 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 113.1 59.5 19 vertex 113.1 59.5 20.6 vertex 42.4 92.5 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 113.1 59.5 19 vertex 42.4 92.5 20.6 vertex 42.4 92.5 19 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 116 65.9 19 vertex 116 65.9 20.6 vertex 113.1 59.5 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 116 65.9 19 vertex 113.1 59.5 20.6 vertex 113.1 59.5 19 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 45.3 98.9 19 vertex 42.4 92.5 19 vertex 42.4 92.5 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 45.3 98.9 19 vertex 42.4 92.5 20.6 vertex 45.3 98.9 20.6 endloop endfacet
facet normal 0 0 -1 outer loop vertex 62.9 62.9 -16 vertex 62.9 66.9 -16 vertex 66.9 66.9 -16 endloop endfacet
facet normal 0 0 -1 outer loop vertex 62.9 62.9 -16 vertex 66.9 66.9 -16 vertex 66.9 62.9 -16 endloop endfacet
facet normal 0 0 1 outer loop vertex 62.9 62.9 0 vertex 66.9 62.9 0 vertex 66.9 66.9 0 endloop endfacet
facet normal 0 0 1 outer loop vertex 62.9 62.9 0 vertex 66.9 66.9 0 vertex 62.9 66.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex 62.9 62.9 -16 vertex 66.9 62.9 -16 vertex 66.9 62.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex 62.9 62.9 -16 vertex 66.9 62.9 0 vertex 62.9 62.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex 62.9 66.9 -16 vertex 62.9 66.9 0 vertex 66.9 66.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex 62.9 66.9 -16 vertex 66.9 66.9 0 vertex 66.9 66.9 -16 endloop endfacet
facet normal -1 0 0 outer loop vertex 62.9 62.9 -16 vertex 62.9 62.9 0 vertex 62.9 66.9 0 endloop endfacet
facet normal -1 0 0 outer loop vertex 62.9 62.9 -16 vertex 62.9 66.9 0 vertex 62.9 66.9 -16 endloop endfacet
facet normal 1 0 0 outer loop vertex 66.9 62.9 -16 vertex 66.9 66.9 -16 vertex 66.9 66.9 0 endloop endfacet
facet normal 1 0 0 outer loop vertex 66.9 62.9 -16 vertex 66.9 66.9 0 vertex 66.9 62.9 0 endloop endfacet
facet normal -0 0 -1 outer loop vertex -5.3 11.7 4 vertex -11.7 5.3 4 vertex -82.4 76 4 endloop endfacet
facet normal 0 0 -1 outer loop vertex -5.3 11.7 4 vertex -82.4 76 4 vertex -76 82.4 4 endloop endfacet
facet normal 0 0 1 outer loop vertex -5.3 11.7 11 vertex -76 82.4 11 vertex -82.4 76 11 endloop endfacet
facet normal 0 0 1 outer loop vertex -5.3 11.7 11 vertex -82.4 76 11 vertex -11.7 5.3 11 endloop endfacet
facet normal 0.707 0.707 0 outer loop vertex -5.3 11.7 4 vertex -76 82.4 4 vertex -76 82.4 11 endloop endfacet
facet normal 0.707 0.707 -0 outer loop vertex -5.3 11.7 4 vertex -76 82.4 11 vertex -5.3 11.7 11 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex -11.7 5.3 4 vertex -11.7 5.3 11 vertex -82.4 76 11 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex -11.7 5.3 4 vertex -82.4 76 11 vertex -82.4 76 4 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex -5.3 11.7 4 vertex -5.3 11.7 11 vertex -11.7 5.3 11 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex -5.3 11.7 4 vertex -11.7 5.3 11 vertex -11.7 5.3 4 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex -76 82.4 4 vertex -82.4 76 4 vertex -82.4 76 11 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex -76 82.4 4 vertex -82.4 76 11 vertex -76 82.4 11 endloop endfacet
facet normal 0.866 0.5 0 outer loop vertex -68.2 79.2 3 vertex -73.7 88.7 3 vertex -73.7 88.7 18 endloop endfacet
facet normal 0.866 0.5 -0 outer loop vertex -68.2 79.2 3 vertex -73.7 88.7 18 vertex -68.2 79.2 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 79.2 3 vertex -73.7 88.7 3 vertex -68.2 79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 79.2 18 vertex -68.2 79.2 18 vertex -73.7 88.7 18 endloop endfacet
facet normal 0 1 0 outer loop vertex -73.7 88.7 3 vertex -84.7 88.7 3 vertex -84.7 88.7 18 endloop endfacet
facet normal 0 1 -0 outer loop vertex -73.7 88.7 3 vertex -84.7 88.7 18 vertex -73.7 88.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 79.2 3 vertex -84.7 88.7 3 vertex -73.7 88.7 3 endloop endfacet
facet normal 0 -0 1 outer loop vertex -79.2 79.2 18 vertex -73.7 88.7 18 vertex -84.7 88.7 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex -84.7 88.7 3 vertex -90.2 79.2 3 vertex -90.2 79.2 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex -84.7 88.7 3 vertex -90.2 79.2 18 vertex -84.7 88.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 79.2 3 vertex -90.2 79.2 3 vertex -84.7 88.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 79.2 18 vertex -84.7 88.7 18 vertex -90.2 79.2 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex -90.2 79.2 3 vertex -84.7 69.7 3 vertex -84.7 69.7 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex -90.2 79.2 3 vertex -84.7 69.7 18 vertex -90.2 79.2 18 endloop endfacet
facet normal -0 0 -1 outer loop vertex -79.2 79.2 3 vertex -84.7 69.7 3 vertex -90.2 79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 79.2 18 vertex -90.2 79.2 18 vertex -84.7 69.7 18 endloop endfacet
facet normal 0 -1 0 outer loop vertex -84.7 69.7 3 vertex -73.7 69.7 3 vertex -73.7 69.7 18 endloop endfacet
facet normal 0 -1 0 outer loop vertex -84.7 69.7 3 vertex -73.7 69.7 18 vertex -84.7 69.7 18 endloop endfacet
facet normal 0 -0 -1 outer loop vertex -79.2 79.2 3 vertex -73.7 69.7 3 vertex -84.7 69.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 79.2 18 vertex -84.7 69.7 18 vertex -73.7 69.7 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex -73.7 69.7 3 vertex -68.2 79.2 3 vertex -68.2 79.2 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex -73.7 69.7 3 vertex -68.2 79.2 18 vertex -73.7 69.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 79.2 3 vertex -68.2 79.2 3 vertex -73.7 69.7 3 endloop endfacet
facet normal -0 0 1 outer loop vertex -79.2 79.2 18 vertex -73.7 69.7 18 vertex -68.2 79.2 18 endloop endfacet
facet normal -0 0 -1 outer loop vertex -42.4 65.9 19 vertex -45.3 59.5 19 vertex -116 92.5 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex -42.4 65.9 19 vertex -116 92.5 19 vertex -113.1 98.9 19 endloop endfacet
facet normal 0 0 1 outer loop vertex -42.4 65.9 20.6 vertex -113.1 98.9 20.6 vertex -116 92.5 20.6 endloop endfacet
facet normal 0 0 1 outer loop vertex -42.4 65.9 20.6 vertex -116 92.5 20.6 vertex -45.3 59.5 20.6 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex -42.4 65.9 19 vertex -113.1 98.9 19 vertex -113.1 98.9 20.6 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex -42.4 65.9 19 vertex -113.1 98.9 20.6 vertex -42.4 65.9 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -45.3 59.5 19 vertex -45.3 59.5 20.6 vertex -116 92.5 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -45.3 59.5 19 vertex -116 92.5 20.6 vertex -116 92.5 19 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -42.4 65.9 19 vertex -42.4 65.9 20.6 vertex -45.3 59.5 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -42.4 65.9 19 vertex -45.3 59.5 20.6 vertex -45.3 59.5 19 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -113.1 98.9 19 vertex -116 92.5 19 vertex -116 92.5 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -113.1 98.9 19 vertex -116 92.5 20.6 vertex -113.1 98.9 20.6 endloop endfacet
facet normal 0 -0 -1 outer loop vertex -65.9 116 19 vertex -59.5 113.1 19 vertex -92.5 42.4 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex -65.9 116 19 vertex -92.5 42.4 19 vertex -98.9 45.3 19 endloop endfacet
facet normal 0 0 1 outer loop vertex -65.9 116 20.6 vertex -98.9 45.3 20.6 vertex -92.5 42.4 20.6 endloop endfacet
facet normal 0 0 1 outer loop vertex -65.9 116 20.6 vertex -92.5 42.4 20.6 vertex -59.5 113.1 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -65.9 116 19 vertex -98.9 45.3 19 vertex -98.9 45.3 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -65.9 116 19 vertex -98.9 45.3 20.6 vertex -65.9 116 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -59.5 113.1 19 vertex -59.5 113.1 20.6 vertex -92.5 42.4 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -59.5 113.1 19 vertex -92.5 42.4 20.6 vertex -92.5 42.4 19 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex -65.9 116 19 vertex -65.9 116 20.6 vertex -59.5 113.1 20.6 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex -65.9 116 19 vertex -59.5 113.1 20.6 vertex -59.5 113.1 19 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -98.9 45.3 19 vertex -92.5 42.4 19 vertex -92.5 42.4 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -98.9 45.3 19 vertex -92.5 42.4 20.6 vertex -98.9 45.3 20.6 endloop endfacet
facet normal 0 0 -1 outer loop vertex -66.9 62.9 -16 vertex -66.9 66.9 -16 vertex -62.9 66.9 -16 endloop endfacet
facet normal 0 0 -1 outer loop vertex -66.9 62.9 -16 vertex -62.9 66.9 -16 vertex -62.9 62.9 -16 endloop endfacet
facet normal 0 0 1 outer loop vertex -66.9 62.9 0 vertex -62.9 62.9 0 vertex -62.9 66.9 0 endloop endfacet
facet normal 0 0 1 outer loop vertex -66.9 62.9 0 vertex -62.9 66.9 0 vertex -66.9 66.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex -66.9 62.9 -16 vertex -62.9 62.9 -16 vertex -62.9 62.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex -66.9 62.9 -16 vertex -62.9 62.9 0 vertex -66.9 62.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex -66.9 66.9 -16 vertex -66.9 66.9 0 vertex -62.9 66.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex -66.9 66.9 -16 vertex -62.9 66.9 0 vertex -62.9 66.9 -16 endloop endfacet
facet normal -1 0 0 outer loop vertex -66.9 62.9 -16 vertex -66.9 62.9 0 vertex -66.9 66.9 0 endloop endfacet
facet normal -1 0 0 outer loop vertex -66.9 62.9 -16 vertex -66.9 66.9 0 vertex -66.9 66.9 -16 endloop endfacet
facet normal 1 0 0 outer loop vertex -62.9 62.9 -16 vertex -62.9 66.9 -16 vertex -62.9 66.9 0 endloop endfacet
facet normal 1 0 0 outer loop vertex -62.9 62.9 -16 vertex -62.9 66.9 0 vertex -62.9 62.9 0 endloop endfacet
facet normal 0 -0 -1 outer loop vertex -11.7 -5.3 4 vertex -5.3 -11.7 4 vertex -76 -82.4 4 endloop endfacet
facet normal 0 0 -1 outer loop vertex -11.7 -5.3 4 vertex -76 -82.4 4 vertex -82.4 -76 4 endloop endfacet
facet normal 0 0 1 outer loop vertex -11.7 -5.3 11 vertex -82.4 -76 11 vertex -76 -82.4 11 endloop endfacet
facet normal 0 0 1 outer loop vertex -11.7 -5.3 11 vertex -76 -82.4 11 vertex -5.3 -11.7 11 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex -11.7 -5.3 4 vertex -82.4 -76 4 vertex -82.4 -76 11 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex -11.7 -5.3 4 vertex -82.4 -76 11 vertex -11.7 -5.3 11 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex -5.3 -11.7 4 vertex -5.3 -11.7 11 vertex -76 -82.4 11 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex -5.3 -11.7 4 vertex -76 -82.4 11 vertex -76 -82.4 4 endloop endfacet
facet normal 0.707 0.707 -0 outer loop vertex -11.7 -5.3 4 vertex -11.7 -5.3 11 vertex -5.3 -11.7 11 endloop endfacet
facet normal 0.707 0.707 0 outer loop vertex -11.7 -5.3 4 vertex -5.3 -11.7 11 vertex -5.3 -11.7 4 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex -82.4 -76 4 vertex -76 -82.4 4 vertex -76 -82.4 11 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex -82.4 -76 4 vertex -76 -82.4 11 vertex -82.4 -76 11 endloop endfacet
facet normal 0.866 0.5 0 outer loop vertex -68.2 -79.2 3 vertex -73.7 -69.7 3 vertex -73.7 -69.7 18 endloop endfacet
facet normal 0.866 0.5 -0 outer loop vertex -68.2 -79.2 3 vertex -73.7 -69.7 18 vertex -68.2 -79.2 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 -79.2 3 vertex -73.7 -69.7 3 vertex -68.2 -79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 -79.2 18 vertex -68.2 -79.2 18 vertex -73.7 -69.7 18 endloop endfacet
facet normal 0 1 0 outer loop vertex -73.7 -69.7 3 vertex -84.7 -69.7 3 vertex -84.7 -69.7 18 endloop endfacet
facet normal 0 1 -0 outer loop vertex -73.7 -69.7 3 vertex -84.7 -69.7 18 vertex -73.7 -69.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 -79.2 3 vertex -84.7 -69.7 3 vertex -73.7 -69.7 3 endloop endfacet
facet normal 0 -0 1 outer loop vertex -79.2 -79.2 18 vertex -73.7 -69.7 18 vertex -84.7 -69.7 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex -84.7 -69.7 3 vertex -90.2 -79.2 3 vertex -90.2 -79.2 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex -84.7 -69.7 3 vertex -90.2 -79.2 18 vertex -84.7 -69.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 -79.2 3 vertex -90.2 -79.2 3 vertex -84.7 -69.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 -79.2 18 vertex -84.7 -69.7 18 vertex -90.2 -79.2 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex -90.2 -79.2 3 vertex -84.7 -88.7 3 vertex -84.7 -88.7 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex -90.2 -79.2 3 vertex -84.7 -88.7 18 vertex -90.2 -79.2 18 endloop endfacet
facet normal -0 0 -1 outer loop vertex -79.2 -79.2 3 vertex -84.7 -88.7 3 vertex -90.2 -79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 -79.2 18 vertex -90.2 -79.2 18 vertex -84.7 -88.7 18 endloop endfacet
facet normal -0 -1 0 outer loop vertex -84.7 -88.7 3 vertex -73.7 -88.7 3 vertex -73.7 -88.7 18 endloop endfacet
facet normal -0 -1 0 outer loop vertex -84.7 -88.7 3 vertex -73.7 -88.7 18 vertex -84.7 -88.7 18 endloop endfacet
facet normal 0 -0 -1 outer loop vertex -79.2 -79.2 3 vertex -73.7 -88.7 3 vertex -84.7 -88.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex -79.2 -79.2 18 vertex -84.7 -88.7 18 vertex -73.7 -88.7 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex -73.7 -88.7 3 vertex -68.2 -79.2 3 vertex -68.2 -79.2 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex -73.7 -88.7 3 vertex -68.2 -79.2 18 vertex -73.7 -88.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex -79.2 -79.2 3 vertex -68.2 -79.2 3 vertex -73.7 -88.7 3 endloop endfacet
facet normal -0 0 1 outer loop vertex -79.2 -79.2 18 vertex -73.7 -88.7 18 vertex -68.2 -79.2 18 endloop endfacet
facet normal 0 -0 -1 outer loop vertex -65.9 -42.4 19 vertex -59.5 -45.3 19 vertex -92.5 -116 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex -65.9 -42.4 19 vertex -92.5 -116 19 vertex -98.9 -113.1 19 endloop endfacet
facet normal 0 0 1 outer loop vertex -65.9 -42.4 20.6 vertex -98.9 -113.1 20.6 vertex -92.5 -116 20.6 endloop endfacet
facet normal 0 0 1 outer loop vertex -65.9 -42.4 20.6 vertex -92.5 -116 20.6 vertex -59.5 -45.3 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -65.9 -42.4 19 vertex -98.9 -113.1 19 vertex -98.9 -113.1 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -65.9 -42.4 19 vertex -98.9 -113.1 20.6 vertex -65.9 -42.4 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -59.5 -45.3 19 vertex -59.5 -45.3 20.6 vertex -92.5 -116 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -59.5 -45.3 19 vertex -92.5 -116 20.6 vertex -92.5 -116 19 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex -65.9 -42.4 19 vertex -65.9 -42.4 20.6 vertex -59.5 -45.3 20.6 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex -65.9 -42.4 19 vertex -59.5 -45.3 20.6 vertex -59.5 -45.3 19 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -98.9 -113.1 19 vertex -92.5 -116 19 vertex -92.5 -116 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -98.9 -113.1 19 vertex -92.5 -116 20.6 vertex -98.9 -113.1 20.6 endloop endfacet
facet normal 0 0 -1 outer loop vertex -116 -65.9 19 vertex -113.1 -59.5 19 vertex -42.4 -92.5 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex -116 -65.9 19 vertex -42.4 -92.5 19 vertex -45.3 -98.9 19 endloop endfacet
facet normal 0 0 1 outer loop vertex -116 -65.9 20.6 vertex -45.3 -98.9 20.6 vertex -42.4 -92.5 20.6 endloop endfacet
facet normal -0 0 1 outer loop vertex -116 -65.9 20.6 vertex -42.4 -92.5 20.6 vertex -113.1 -59.5 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -116 -65.9 19 vertex -45.3 -98.9 19 vertex -45.3 -98.9 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex -116 -65.9 19 vertex -45.3 -98.9 20.6 vertex -116 -65.9 20.6 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex -113.1 -59.5 19 vertex -113.1 -59.5 20.6 vertex -42.4 -92.5 20.6 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex -113.1 -59.5 19 vertex -42.4 -92.5 20.6 vertex -42.4 -92.5 19 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -116 -65.9 19 vertex -116 -65.9 20.6 vertex -113.1 -59.5 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex -116 -65.9 19 vertex -113.1 -59.5 20.6 vertex -113.1 -59.5 19 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -45.3 -98.9 19 vertex -42.4 -92.5 19 vertex -42.4 -92.5 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex -45.3 -98.9 19 vertex -42.4 -92.5 20.6 vertex -45.3 -98.9 20.6 endloop endfacet
facet normal 0 0 -1 outer loop vertex -66.9 -66.9 -16 vertex -66.9 -62.9 -16 vertex -62.9 -62.9 -16 endloop endfacet
facet normal 0 0 -1 outer loop vertex -66.9 -66.9 -16 vertex -62.9 -62.9 -16 vertex -62.9 -66.9 -16 endloop endfacet
facet normal 0 0 1 outer loop vertex -66.9 -66.9 0 vertex -62.9 -66.9 0 vertex -62.9 -62.9 0 endloop endfacet
facet normal 0 0 1 outer loop vertex -66.9 -66.9 0 vertex -62.9 -62.9 0 vertex -66.9 -62.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex -66.9 -66.9 -16 vertex -62.9 -66.9 -16 vertex -62.9 -66.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex -66.9 -66.9 -16 vertex -62.9 -66.9 0 vertex -66.9 -66.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex -66.9 -62.9 -16 vertex -66.9 -62.9 0 vertex -62.9 -62.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex -66.9 -62.9 -16 vertex -62.9 -62.9 0 vertex -62.9 -62.9 -16 endloop endfacet
facet normal -1 0 0 outer loop vertex -66.9 -66.9 -16 vertex -66.9 -66.9 0 vertex -66.9 -62.9 0 endloop endfacet
facet normal -1 0 0 outer loop vertex -66.9 -66.9 -16 vertex -66.9 -62.9 0 vertex -66.9 -62.9 -16 endloop endfacet
facet normal 1 0 0 outer loop vertex -62.9 -66.9 -16 vertex -62.9 -62.9 -16 vertex -62.9 -62.9 0 endloop endfacet
facet normal 1 0 0 outer loop vertex -62.9 -66.9 -16 vertex -62.9 -62.9 0 vertex -62.9 -66.9 0 endloop endfacet
facet normal 0 0 -1 outer loop vertex 5.3 -11.7 4 vertex 11.7 -5.3 4 vertex 82.4 -76 4 endloop endfacet
facet normal 0 0 -1 outer loop vertex 5.3 -11.7 4 vertex 82.4 -76 4 vertex 76 -82.4 4 endloop endfacet
facet normal 0 0 1 outer loop vertex 5.3 -11.7 11 vertex 76 -82.4 11 vertex 82.4 -76 11 endloop endfacet
facet normal -0 0 1 outer loop vertex 5.3 -11.7 11 vertex 82.4 -76 11 vertex 11.7 -5.3 11 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex 5.3 -11.7 4 vertex 76 -82.4 4 vertex 76 -82.4 11 endloop endfacet
facet normal -0.707 -0.707 0 outer loop vertex 5.3 -11.7 4 vertex 76 -82.4 11 vertex 5.3 -11.7 11 endloop endfacet
facet normal 0.707 0.707 -0 outer loop vertex 11.7 -5.3 4 vertex 11.7 -5.3 11 vertex 82.4 -76 11 endloop endfacet
facet normal 0.707 0.707 0 outer loop vertex 11.7 -5.3 4 vertex 82.4 -76 11 vertex 82.4 -76 4 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex 5.3 -11.7 4 vertex 5.3 -11.7 11 vertex 11.7 -5.3 11 endloop endfacet
facet normal -0.707 0.707 0 outer loop vertex 5.3 -11.7 4 vertex 11.7 -5.3 11 vertex 11.7 -5.3 4 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex 76 -82.4 4 vertex 82.4 -76 4 vertex 82.4 -76 11 endloop endfacet
facet normal 0.707 -0.707 0 outer loop vertex 76 -82.4 4 vertex 82.4 -76 11 vertex 76 -82.4 11 endloop endfacet
facet normal 0.866 0.5 0 outer loop vertex 90.2 -79.2 3 vertex 84.7 -69.7 3 vertex 84.7 -69.7 18 endloop endfacet
facet normal 0.866 0.5 -0 outer loop vertex 90.2 -79.2 3 vertex 84.7 -69.7 18 vertex 90.2 -79.2 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 -79.2 3 vertex 84.7 -69.7 3 vertex 90.2 -79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 -79.2 18 vertex 90.2 -79.2 18 vertex 84.7 -69.7 18 endloop endfacet
facet normal 0 1 0 outer loop vertex 84.7 -69.7 3 vertex 73.7 -69.7 3 vertex 73.7 -69.7 18 endloop endfacet
facet normal 0 1 -0 outer loop vertex 84.7 -69.7 3 vertex 73.7 -69.7 18 vertex 84.7 -69.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 -79.2 3 vertex 73.7 -69.7 3 vertex 84.7 -69.7 3 endloop endfacet
facet normal 0 -0 1 outer loop vertex 79.2 -79.2 18 vertex 84.7 -69.7 18 vertex 73.7 -69.7 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex 73.7 -69.7 3 vertex 68.2 -79.2 3 vertex 68.2 -79.2 18 endloop endfacet
facet normal -0.866 0.5 0 outer loop vertex 73.7 -69.7 3 vertex 68.2 -79.2 18 vertex 73.7 -69.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 -79.2 3 vertex 68.2 -79.2 3 vertex 73.7 -69.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 -79.2 18 vertex 73.7 -69.7 18 vertex 68.2 -79.2 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex 68.2 -79.2 3 vertex 73.7 -88.7 3 vertex 73.7 -88.7 18 endloop endfacet
facet normal -0.866 -0.5 0 outer loop vertex 68.2 -79.2 3 vertex 73.7 -88.7 18 vertex 68.2 -79.2 18 endloop endfacet
facet normal -0 0 -1 outer loop vertex 79.2 -79.2 3 vertex 73.7 -88.7 3 vertex 68.2 -79.2 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 -79.2 18 vertex 68.2 -79.2 18 vertex 73.7 -88.7 18 endloop endfacet
facet normal -0 -1 0 outer loop vertex 73.7 -88.7 3 vertex 84.7 -88.7 3 vertex 84.7 -88.7 18 endloop endfacet
facet normal -0 -1 0 outer loop vertex 73.7 -88.7 3 vertex 84.7 -88.7 18 vertex 73.7 -88.7 18 endloop endfacet
facet normal 0 -0 -1 outer loop vertex 79.2 -79.2 3 vertex 84.7 -88.7 3 vertex 73.7 -88.7 3 endloop endfacet
facet normal 0 0 1 outer loop vertex 79.2 -79.2 18 vertex 73.7 -88.7 18 vertex 84.7 -88.7 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex 84.7 -88.7 3 vertex 90.2 -79.2 3 vertex 90.2 -79.2 18 endloop endfacet
facet normal 0.866 -0.5 0 outer loop vertex 84.7 -88.7 3 vertex 90.2 -79.2 18 vertex 84.7 -88.7 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 79.2 -79.2 3 vertex 90.2 -79.2 3 vertex 84.7 -88.7 3 endloop endfacet
facet normal -0 0 1 outer loop vertex 79.2 -79.2 18 vertex 84.7 -88.7 18 vertex 90.2 -79.2 18 endloop endfacet
facet normal 0 0 -1 outer loop vertex 42.4 -65.9 19 vertex 45.3 -59.5 19 vertex 116 -92.5 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex 42.4 -65.9 19 vertex 116 -92.5 19 vertex 113.1 -98.9 19 endloop endfacet
facet normal 0 0 1 outer loop vertex 42.4 -65.9 20.6 vertex 113.1 -98.9 20.6 vertex 116 -92.5 20.6 endloop endfacet
facet normal -0 0 1 outer loop vertex 42.4 -65.9 20.6 vertex 116 -92.5 20.6 vertex 45.3 -59.5 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 42.4 -65.9 19 vertex 113.1 -98.9 19 vertex 113.1 -98.9 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 42.4 -65.9 19 vertex 113.1 -98.9 20.6 vertex 42.4 -65.9 20.6 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex 45.3 -59.5 19 vertex 45.3 -59.5 20.6 vertex 116 -92.5 20.6 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex 45.3 -59.5 19 vertex 116 -92.5 20.6 vertex 116 -92.5 19 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 42.4 -65.9 19 vertex 42.4 -65.9 20.6 vertex 45.3 -59.5 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 42.4 -65.9 19 vertex 45.3 -59.5 20.6 vertex 45.3 -59.5 19 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 113.1 -98.9 19 vertex 116 -92.5 19 vertex 116 -92.5 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 113.1 -98.9 19 vertex 116 -92.5 20.6 vertex 113.1 -98.9 20.6 endloop endfacet
facet normal 0 0 -1 outer loop vertex 65.9 -116 19 vertex 59.5 -113.1 19 vertex 92.5 -42.4 19 endloop endfacet
facet normal 0 0 -1 outer loop vertex 65.9 -116 19 vertex 92.5 -42.4 19 vertex 98.9 -45.3 19 endloop endfacet
facet normal 0 0 1 outer loop vertex 65.9 -116 20.6 vertex 98.9 -45.3 20.6 vertex 92.5 -42.4 20.6 endloop endfacet
facet normal 0 -0 1 outer loop vertex 65.9 -116 20.6 vertex 92.5 -42.4 20.6 vertex 59.5 -113.1 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 65.9 -116 19 vertex 98.9 -45.3 19 vertex 98.9 -45.3 20.6 endloop endfacet
facet normal 0.906 -0.423 0 outer loop vertex 65.9 -116 19 vertex 98.9 -45.3 20.6 vertex 65.9 -116 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 59.5 -113.1 19 vertex 59.5 -113.1 20.6 vertex 92.5 -42.4 20.6 endloop endfacet
facet normal -0.906 0.423 0 outer loop vertex 59.5 -113.1 19 vertex 92.5 -42.4 20.6 vertex 92.5 -42.4 19 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 65.9 -116 19 vertex 65.9 -116 20.6 vertex 59.5 -113.1 20.6 endloop endfacet
facet normal -0.423 -0.906 0 outer loop vertex 65.9 -116 19 vertex 59.5 -113.1 20.6 vertex 59.5 -113.1 19 endloop endfacet
facet normal 0.423 0.906 0 outer loop vertex 98.9 -45.3 19 vertex 92.5 -42.4 19 vertex 92.5 -42.4 20.6 endloop endfacet
facet normal 0.423 0.906 -0 outer loop vertex 98.9 -45.3 19 vertex 92.5 -42.4 20.6 vertex 98.9 -45.3 20.6 endloop endfacet
facet normal 0 0 -1 outer loop vertex 62.9 -66.9 -16 vertex 62.9 -62.9 -16 vertex 66.9 -62.9 -16 endloop endfacet
facet normal 0 0 -1 outer loop vertex 62.9 -66.9 -16 vertex 66.9 -62.9 -16 vertex 66.9 -66.9 -16 endloop endfacet
facet normal 0 0 1 outer loop vertex 62.9 -66.9 0 vertex 66.9 -66.9 0 vertex 66.9 -62.9 0 endloop endfacet
facet normal 0 0 1 outer loop vertex 62.9 -66.9 0 vertex 66.9 -62.9 0 vertex 62.9 -62.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex 62.9 -66.9 -16 vertex 66.9 -66.9 -16 vertex 66.9 -66.9 0 endloop endfacet
facet normal 0 -1 0 outer loop vertex 62.9 -66.9 -16 vertex 66.9 -66.9 0 vertex 62.9 -66.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex 62.9 -62.9 -16 vertex 62.9 -62.9 0 vertex 66.9 -62.9 0 endloop endfacet
facet normal 0 1 0 outer loop vertex 62.9 -62.9 -16 vertex 66.9 -62.9 0 vertex 66.9 -62.9 -16 endloop endfacet
facet normal -1 0 0 outer loop vertex 62.9 -66.9 -16 vertex 62.9 -66.9 0 vertex 62.9 -62.9 0 endloop endfacet
facet normal -1 0 0 outer loop vertex 62.9 -66.9 -16 vertex 62.9 -62.9 0 vertex 62.9 -62.9 -16 endloop endfacet
facet normal 1 0 0 outer loop vertex 66.9 -66.9 -16 vertex 66.9 -62.9 -16 vertex 66.9 -62.9 0 endloop endfacet
facet normal 1 0 0 outer loop vertex 66.9 -66.9 -16 vertex 66.9 -62.9 0 vertex 66.9 -66.9 0 endloop endfacet
endsolid quad
```

</details>

### More from the roll

- **[DriveSense](https://github.com/AtharvVatsal/DriveSense)**: the perception layer of an autonomous car, trained on BDD100K (about 70K training and 20K validation images) with Cityscapes alongside. The question I care about is what the rest of the system does with a detection.
- **[LZ-Quant](https://github.com/AtharvVatsal/lz-quant)**: a real-time trading engine, built around the path from data to signal to model to decision to execution. Latency, noisy inputs and determinism matter here, and so does the gap between a good backtest and a useful system.
- **[YOLOv8 object detection](https://github.com/AtharvVatsal?tab=repositories&q=yolo)**: real-time detection from preprocessing to on-screen boxes, built to understand each step's trade-offs rather than treat the model as a black box.
- **[Sacred Heart School](https://github.com/AtharvVatsal/SacredHeartWebsite)**: a website redesign in Next.js and Sanity CMS, for people who are just trying to find something.

## How I work

<img src="assets/loop-dial.svg" width="100%" alt="A camera mode dial clicks through seven steps: find an interesting problem, understand the constraints, build the smallest useful version, measure it, break it, figure out why, iterate. Then it goes round again.">

I lean towards evidence over vibes, metrics over adjectives and experiments over assumptions. When there's a model involved, "the model said so" is not an evaluation strategy.

<details>
<summary><b>Things I keep relearning</b></summary>
<br>

- ML is usually a data problem before it's a model problem. Bad inputs, weak labels and a misread distribution can make a brilliant architecture irrelevant.
- Shipping changes what "good" means. A model that performs well in isolation is interesting. A system that survives real use is more interesting.
- Low-level knowledge makes high-level engineering better. Working closer to the machine makes abstractions easier to reason about, and easier to question.
- People don't experience your code. They experience the thing it makes.
- Real-world data never arrives looking like a Kaggle dataset.

</details>

## Behind the camera

<!-- photos:start -->
<a href="https://atharvvatsal.com"><img src="assets/strip-photos.svg" width="100%" alt="Three of my photographs: a hill town under monsoon cloud, a langur in a tree at golden hour, and a stunt rider in a cloud of tyre smoke."></a>
<!-- photos:end -->

I've photographed Riviera and graVITas, VIT's cultural and technical fests, and worked on reels, video, podcasts and social content along the way. For graVITas '26 I was the student organiser of the Press & Media committee, a team of 60+ across press, media and broadcasting. We covered about 237 events, published around 300 pieces of content, had 6.7M+ reach over 90 days, and grew Instagram 36% from a base of roughly 9K.

Running that team felt a lot like running a distributed system with people in the loop: ownership, handoffs, latency, and recovering when something fails. It made me a better builder.

Photography changed how I build software too. Something can work perfectly and still feel terrible to use, and that gap is what I pay attention to. My photographs are on [atharvvatsal.com](https://atharvvatsal.com).

## Languages and tools

<!-- languages:start -->
<img src="assets/languages.svg" width="100%" alt="Share of code by language across my repositories: TypeScript 43.3%, Python 29.5%, JavaScript 10.7%, Jupyter Notebook 10.3%, Rust 4.1%, CSS 1.6%, Other 0.6%.">
<!-- languages:end -->

Measured from my public repositories and redrawn every Monday by a GitHub Action in this repo.

**Languages:** Python, C++, C, Rust, Java, JavaScript, SQL, R, MATLAB, Bash<br>
**ML and data:** TensorFlow, scikit-learn, ONNX Runtime, spaCy, NumPy, Pandas, Matplotlib, Seaborn, Plotly, Power BI<br>
**Areas:** computer vision, NLP, deep learning, reinforcement learning, image processing, statistics<br>
**Software:** React, Next.js, Tailwind CSS, Tauri, Sanity CMS, Linux, Git

## Experience and education

**ML and Data Science Intern**, Department of Digital Technologies & Governance, Government of Himachal Pradesh. May to July 2025.<br>
Data cleaning and exploratory analysis, predictive models with scikit-learn, Pandas pipelines, and dashboards in Power BI and Plotly.

**B.Tech in Computer Science and Engineering (AI and ML)**, Vellore Institute of Technology. Final year.<br>
Coursework includes machine learning, deep learning, computer vision, machine vision, digital image processing, speech and language processing, system design and computer architecture.

## What I'm looking for

Roles in ML engineering, computer vision, ML systems, data science and applied research, on a team that cares about the whole loop: understand, build, measure, learn, improve. The best way to reach me is through [atharvvatsal.com](https://atharvvatsal.com).

*Not everything here is polished. Some repositories are finished projects, some are experiments, and some are what was left after I tried to understand something properly. I'd rather show what I was curious enough to build.*

<a href="https://atharvvatsal.com"><img src="assets/end-of-roll.svg" width="100%" alt="End of roll. atharvvatsal.com"></a>
