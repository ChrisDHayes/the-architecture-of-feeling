# Designing the Architecture of Feeling: When Data Visualization Becomes an Experience

*What four decades of Depeche Mode taught me about visualizing data, designing for discovery and respecting the limits of measurement.*

Christopher Hayes

## The most important design decision was to go backwards

I have been listening to Depeche Mode since I was fourteen. *Music for the Masses* was my gateway into their music, and I remember repeatedly returning to *Never Let Me Down Again* before working backwards through their earlier albums. I attended my first Toronto concert in 1988. The music has been part of my life ever since.

As someone who has spent much of my career working with data, I wanted to explore the band from another perspective. Could I make the relationships between recordings visible? Could I reveal how the music changed, what remained familiar and what might surprise even a lifelong devotee?

That became *The Architecture of Feeling*, an interactive exhibition that combines music information retrieval, data visualization, personal narrative and discovery.

The most useful lesson, however, came when I thought I had made the experience better and realized I had made parts of it worse.

I had developed a newer version with six analytical instruments, 24 viewing modes and an increasingly sophisticated exploration environment. There was more functionality, more evidence and more choice. Yet when I returned to the earlier version, V3.2, I preferred the way it felt.

The earlier experience invited me into a story. The newer one increasingly invited me to operate an interface.

**I had improved the analytical system without necessarily improving the experience of using it.**

![Two actual development screenshots, showing the V4 Beta 2 opening and the restored V3.2-inspired opening in Beta 2.2.](images/01_return_to_identity.jpg)

*Figure 1. Two actual development builds: V4 Beta 2 (left) and Beta 2.2 (right). The latter restores the earlier project's visual identity and editorial hierarchy while retaining the newer analytical engine. This is a design comparison, not a measured usability result.*

## 1. Design the experience before designing the charts

It is tempting to begin a visualization project by asking which charts to build. In retrospect, the more useful question was: what do I want the audience to experience, understand and discover?

I was designing for at least three different audiences: someone who loves the band, someone curious about the relationships within its music, and someone interested in the research methods. Requiring all three to encounter the same level of complexity at the same time was unnecessary.

The solution was to stop treating every analytical capability as a destination in the main narrative. Instead, the story would establish the question, a visualization would reveal something interesting, and a deeper analytical instrument would be available when curiosity warranted it.

This is consistent with the balance between author-directed narrative and reader-directed exploration described by Segel and Heer in [Narrative Visualization: Telling Stories with Data](https://vis.stanford.edu/papers/narrative.html) (2010). My challenge was to make that balance work across an entire exhibition rather than within one chart.

I returned to V3.2's animated sigil, typography, restrained crimson palette and editorial composition. Those elements were not obstacles to progress. They were part of the identity I wanted to protect.

The decision was to use V3.2 as the canvas and V4 as the engine.

## 2. Scrollytelling is not animation

Another lesson came when I discovered that I had restored individual scroll-driven exhibits without fully restoring the flow of the experience.

A chart that changes as the reader scrolls can still be an isolated chart. What matters is whether the next visual state answers a question established by the preceding one. Motion is useful when it reveals a relationship, directs attention or preserves a sense of continuity. Otherwise, it is simply movement.

Consider the evolution of the band's sound. Rather than begin with an album-distance matrix, I introduce the chronological catalogue, reveal measured acoustic profiles, direct attention to an unusually large consecutive-album difference and then show how albums separated by years can nevertheless exhibit similar characteristics.

![Actual Sonic Flowfield scrollytelling exhibit with acoustic profiles and a narrative annotation about creative departure.](images/02_scroll_to_discovery.jpg)

*Figure 2. Beta 2.3's measured Sonic Flowfield. A persistent visual canvas changes perspective as the accompanying narrative advances. The reader can open the full analytical instrument afterwards.*

I call this the Guided Discovery Framework: establish a question, teach the visual language, reveal a finding, invite exploration, help interpret the result and return to the story.

The order matters. Giving someone a filter before they understand why they might use it creates work. Giving them the same filter after an intriguing discovery creates an opportunity.

I also wanted scrolling to work as a complete narrative path on a phone, not merely as transport between buttons. Manual controls remain available, and reduced-motion preferences matter. The cinematic ambition should never make the experience inaccessible.

## 3. Give complex structures a language people can use

The radial dendrogram became the signature visualization. It organizes 147 eligible archival recording candidates according to similarities across ten normalized acoustic descriptors. It was visually compelling, but its initial design made finding a particular recording harder than it should have been.

A larger tree alone would not solve the problem. More labels would create clutter; more controls would introduce another kind of complexity. I needed to provide different levels of orientation.

The redesign introduced a full-catalogue overview, searchable recordings, focused subtrees, a direct-neighbour view and a readable branch list. A contextual inspector keeps the selected song visible while the audience explores. This draws on Shneiderman's [visual information-seeking approach](https://drum.lib.umd.edu/items/155a868e-fb83-4115-9899-9187ea8c0498) (1996), as well as Heer and Shneiderman's [work on interactive visual analysis](https://doi.org/10.1145/2133416.2146416) (2012).

Then came a different design problem: the branches had no memorable names.

I chose names such as *Quiet Voltage*, *Polished Pulse*, *Electric Edge* and *Steady Glow*. Each was grounded in the actual group membership and measured profile under the balanced model. The names offered a vocabulary for navigating a structure that otherwise remained abstract.

![Actual Living Sonic Universe showing the radial hierarchy, colour-coded families and a selected recording inspector.](images/03_sonic_universe.jpg)

*Figure 3. The named-family prototype, later incorporated into the main experience. Colour distinguishes calculated subtrees; the family selector and recording inspector provide alternative entry points.*

Naming brings its own responsibility. An evocative name can make a statistical grouping appear more definitive than it is. The families are editorial interpretations of a particular analytical configuration, not established musical genres or emotional categories. Changing the weights can reorganize the tree.

That is why I retained the Acoustic Mixing Desk and introduced a distinction between baseline names and recalculated groups. A useful label should make an abstraction easier to explore without concealing the choices that created it.

## 4. Make evidence accessible without making it the story

In earlier iterations, I placed a detailed evidence contract prominently in the exhibition. It was important while developing the research, but I began to question whether every visitor should have to encounter it before engaging with the music.

Removing it entirely would have sacrificed transparency. Keeping it in the main flow would have disrupted the narrative.

I settled on three layers of disclosure. The story contains short evidence labels and essential limitations. The interactive exhibits offer definitions, context and interpretation guidance. The research library contains the full methods, source provenance and sensitivity results.

This is not permission to hide inconvenient findings. A limitation that materially changes the interpretation belongs beside the visualization. More detailed supporting evidence can remain available on demand.

*The Space Between* is a useful example. I wanted to illustrate how removing musical layers changes the perception of texture and space. The archival dataset contains recording-level acoustic descriptors, not verified time-resolved silence intervals or isolated instrumental stems. The educational subtraction experiment is therefore clearly identified as illustrative and separated from the actual recording-level comparisons.

![Actual Space Between subtraction laboratory and its four conceptual musical layers.](images/04_space_between.jpg)

*Figure 4. Beta 2.4's interactive educational illustration. Removing a conceptual layer is not a measurement of the original song or a manipulation of its actual audio.*

The same principle guided the acoustic hierarchy: I deliberately left missing evidence visible rather than inventing a profile for the 2023 album *Memento Mori*.

**An honest visualization does not need to answer every question. It needs to make clear which questions it can answer.**

## 5. Let the audience become part of the experience

I started this project with my own favourite songs, but I did not want the audience simply to inherit my preferences.

A visitor can select their own gateway recording, collect favourites, explore nearby recordings and create a personal musical portrait. The selected song can follow them across analytical views. The resulting experience supports discovery rather than claiming to predict what someone will enjoy.

There is a difference between adding interactivity and giving the audience agency. Clicking a control is interactivity. Being able to pursue a personally meaningful question, carry the result into another view and return without losing context is agency.

The decision to connect the instruments matters more to me than the number of controls we implemented.

## 6. Know when data should give way to memory

The photographs from the November 2023 Toronto concert changed my understanding of the project's ending. I could describe the band's history, show acoustic relationships and explore listening behaviour. But none of that could communicate what it meant to be standing in an arena again, more than three decades after my first Toronto concert, sharing the music with my family.

I introduced a photographic sequence immediately before the final chapter, *Home*. Instead of a gallery, the images provide moments of arrival, anticipation, immersion, remembrance, connection and continuity.

![Actual Memory Layer showing the Toronto 2023 concert stage and a reflective narrative moment.](images/05_memory_layer.jpg)

*Figure 5. Beta 2.6's photographic Memory Layer. A personal concert photograph carries the narrative towards Home. Photo supplied by the author; publication subject to final review.*

There was a temptation to add more: a soundtrack, additional exhibits, more photographs. I deliberately deferred the Listening Layer. Sound could add considerable value, particularly to a comparison between recordings, but it introduces rights, playback and accessibility questions. It also changes the pacing of the story. I would rather introduce it thoughtfully than simply because it is possible.

For me, the photographs belong precisely where the data reaches its limits. They document my experience, not the emotional character of a recording or the preferences of other listeners.

## 7. Treat iteration as a design method

This project reinforced a lesson that is applicable well beyond music visualization: a functioning implementation is not the same thing as a successful design.

Munzner's [nested model for visualization design and validation](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/) (2009) is helpful here because it separates the domain problem, analytical abstraction, visual encoding and implementation. Success at one level cannot guarantee success at another.

My process became one of building expansively, curating selectively, refining deliberately and validating continuously. I preserved earlier versions, compared designs and challenged my own research. AI supported the development, implementation and drafting, but the choices about the story, its meaning and what to preserve remained mine.

The current private release candidate has passed 378 scripted assertions across Chromium viewport and static-integrity checks. These are repeated functional checks, not evidence that a representative audience prefers the design. Cross-browser, screen-reader and physical-device testing remain open, and the archived acoustic data has its own documented limitations.

The distinction matters. I can demonstrate that a particular interaction works. I cannot claim, without further evaluation, that every audience finds it intuitive or emotionally engaging.

## What I learned

I used to think of the challenge as making the music visible. Now I think of it as creating conditions in which a person can discover something about the music, and perhaps something about their own relationship with it.

The most important design work was not always adding another feature. Sometimes it was restoring the original logo, removing an unnecessary barrier, naming a branch, leaving a gap in the data, or allowing a photograph to speak for itself.

Data visualization is often described as a way to reveal what is hidden in data. This project reminded me that the hidden thing is not always in the data.

**Data can reveal the architecture of music. Only the listener can reveal the architecture of feeling.**

---

*The Architecture of Feeling* is an independently developed project by Christopher Hayes. The [currently published V3.2 experience](https://chrisdhayes.github.io/the-architecture-of-feeling/) remains available; the expanded V4 exhibition and its companion research essay are awaiting final publication. This article is an author-review draft based on the actual development iterations, not a report of a controlled usability study.
