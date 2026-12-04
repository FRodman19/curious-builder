# An existing app with its look in the code

Pull the Ground from the code; never invent a look the app does not have.

**Web, Tauri, Electron:** find the app's stylesheet(s) and component markup. Paste the stylesheet unchanged into the template's `appcss` block and build states from the app's real class names. If the styles are split across files, bundle the ones the feature's screens use.

**Flutter, SwiftUI, React Native, Android:** find the theme (colours, text styles, spacing, radius, the main components). Translate it once into CSS variables and a few component classes in `screens/ground/ground.css`, keeping the app's own names (`--gol-accent` stays `--gol-accent`). Note at the top of that file which source file each value came from, so it can be checked again after the app changes.

**Check the copy is faithful:** take a screenshot of one real screen (simulator or device), draw the same screen from the Ground, and put the two side by side on the Ground page. Fix the Ground until they match. This one comparison is what makes every later page trustworthy.

**No clear system** (screens disagree, styles scattered): make a Ground audit instead. Screenshot every screen, group what differs (five greys, three button shapes), and propose the one look they should share as questions with your picks. The person decides; then build the Ground.

**The App map:** if there is none, draw only the screens around this feature now, from the real app. The map grows feature by feature.
