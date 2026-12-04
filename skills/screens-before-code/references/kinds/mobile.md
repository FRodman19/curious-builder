# Mobile app (iOS, Android, Flutter, SwiftUI, React Native)

**The screen:** the phone at its point size. Default 390 × 844 (a current iPhone); also draw the tight states on the smallest phone the app supports (375 × 667) when space is the question. Landscape (844 × 390) is its own state when the app turns.

**Draw the phone, not a box:** status bar with a real time, the notch or island, the home indicator, safe areas. When a text field has focus, draw the keyboard: it takes about 40% of the screen, and that is where most layouts break. Set `PAGE.frame.device = 'phone'` in the template.

**Light and dark:** when the app has both, show each state as a pair side by side (`PAGE.pairs = true`). Dark mode is not an inversion; check both read well.

**Components and tokens:** list on each state what it uses (`uses: ['RecordButton', '--accent']`), from the app's design system, so the builder reaches for the right pieces.

**Platform rules:** add the ones that bite to the page's rules list: touch targets at least 44 pt (Apple) or 48 dp (Material), the back gesture, system sheets and permission prompts drawn as the system draws them (never a look-alike), Dynamic Type at the largest size for one state.

**States phones always have:** first launch, permission asked, permission refused, offline, the app sent to the background and back, a notification arriving, low storage, the keyboard up.

**View it on the phone.** The person should step through the page on their own phone: the page must work at phone width, and a published link is the easiest way to get it there.
