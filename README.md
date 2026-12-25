# Wandergrove

Wandergrove is a platform for ecosystems health and rewilding.

## About this document

Wandergrove is managed as a monorepo, and consists of several applications. This document serves as an introduction. Each application and module has their own README files that detail out more of the standards.

Each of these applications may start out as somethjing 

## Applications

### Core

Wandergrove Core is the center of the platform. It consists of the data pipeline, database, and API that feeds all of the data.

#### Data Pipeline (ETL)

This system is what downloads (extract), transforms, and loads the data into Wandergrove's database.

#### DB

This system contains the core data for Wandergrove.

#### API

This systems takes REST API requests and returns data back from the DB. This may eventually evolve into a full scale customer facing API.

#### Frontend

Eventually, there will be a build out more of an front-end interface containing a Wiz.io like interface. This will allow you to write graph queries with a map overlay. You could specify automations, integrations, and "rules" that are basically graph queries that fire off alerts and integrations.

## Early Warning

With iNaturalist observation and data on invasive species, this system can detect newly observed invasives to subscribers within particular geographical zones and deliver alerts to them with the exact location(s) identified.

The system targets land trusts, nature centers, and preserves.

Phase 2 of this system may use more advanced insights such as satellite or remote sensing data to provide alterative data sources of invasive species.

## Rewilding Planner

The system targets home owners looking for a healthier and more ecologically friendly backyard. This comes from a personal need with the forest in my own backwyard that has sustained a lot of damage from recently cleared invasives.

Given that there are free planners online this product must be differentiated in a number of ways without getting into the complexity of something like VectorWorks. Depending on what level of intricacy this product serves may dictate the pricing model. For more simple version of this tool, ad-revenue may be enough. For more advanced versions, a buy it for life or pay per design may make more sense. Subscriptions don't make sense unless it's a business using the software, and I'd find that unlikely given the range of professional tools.

What features are relevant?

- Walking the land -> Inventory the character. What draws you in? What is uncomfortable? An open forest? Woodlands? Grasslands? Maybe the user can pick this? Helps to pre-determine the "archetype" of the landscape.
- Mapping the space -> Ranges anywhere from requiring you to pre-measure the area and draw sqaures in the app, to using your camera and satellite to get a 3d topology of the landscape.
- Understand the conditions -> What are the seasons and growing zones? What sun and water and soil conditions are we dealing with? What are the corrolaries - for example, if the archetype is a forest, what is the most common type of forest nearby?
- Identify human needs -> How ornamental or functional must the space be? Formal or informal? Desired non-native plants (that aren't invasive)
- Create the guiding principles of the yard -> this is the guide for the design decisions. It should be short, action-oriented.
- The design itself -> this could be totally manual, with a pallete of plants and hardscaping to pick from, or it could suggest things, or it could fully generate the scene. Layer the plants by those that provide structure, seasonals, ground cover, and temporary filler species.
- Dimensions -> 2d planners are most common for laypeople, they focus on top-down view. But a perspective view is also important, and 3D would be very immersive. There's also the dimension of time and seasonality.
- Scoring -> Consider the idea of an ecological score based on how native species are, and the homes species create. For example, White Oaks in Pennsylvania will support more species, and therefore may net a higher score than a Zelkova.
- Pricing -> present design cost options based on what is present in the design and a grand total estimate.
- Maintenace -> another score, one for how much one has to maintain the land
- Purchase plants directly -> find local nurseries that can provide different seeds/plugs/plants and directly pair the user with them.
- Hire contractors -> generate the plan and hire contractors to do the work

The more of these features present, and better they are implemented, the higher the quality.

## Returning Companion

A companion for returning to one place in nature that is yours; a particular bend, a slope, a patch of woods. Not nature in general but a place special to you.

It gets you out there, offers gentle guidance when you need it, and then steps aside.

What you notice is entirely up to you. Record however feels natural. Type a line, take a photo, leave a voice memo, sketch, or take a rubbing.

Keep a physical naturalist journal and let the app hold the lighter layer: date, place, weather, an optional snapshot of the page. Full digital, full physical, or somewhere between.

Over seasons and years, your returns accumulate into something irreplaceable: one place known deeply across time, in a way no one else can replicate. When you want to go deeper on particulars, It points you outward: to iNaturalist for identification, to John Muir Laws for journaling practice.

If you choose, your observations can contribute to real research. At scale, thousands of people each knowing their own patch of ground intimately becomes a distributed ecological memory that no satellite can replace; noticing what arrives earlier, what's gone quiet, what's changed.

Its a personal practice and a reason to put the phone down. But it's also an act of resistance against the loss of something the modern world is forgetting: that a piece of land deserves to be known, and that knowing it is itself a form of care.

## Teacher Trees

A contemplative tree-companion app that invites you to slow down, breathe, and reconnect with the wisdom of the forest. Rather than focusing on data collection or focusing on nature as an object of study, Wandergrove helps users meet individual trees with presence—capturing a photo or simple description and receiving a gentle, personalized reflection or meditation shaped by that encounter. 

Each tree becomes a companion with its own story, lessons, and atmosphere, encouraging users to return across seasons, notice subtle changes, and build a long-term relationship rooted in care and curiosity. Soft, optional soundscapes and a guiding dialog deepen the sense of stillness without distracting from the tree itself, and users can revisit their growing “Grove” of tree companions—each carrying memories, reflections, and shared moments.

Wandergrove emphasizes ritual, emotional depth, and ongoing connection rather than gamification, creating a quiet refuge where technology helps users step more fully into the living world. The experience is designed to feel intimate, spiritually resonant, and profoundly simple: one tree, one moment, one breath at a time.

## Pokedex

Scavenger hunt application (not unlike Seek) where users have a local Pokedex of species. Players try to complete their Pokedex by capturing photos and audio of species that are in the area. Ideally, this application would partner with iNaturalist, establishing authorization, so I'm not reinventing the ML wheel and the actual data goes to scientific research and Wandergrove's backend.

The application would be setup like an actual Pokedex, with organizerd entries, a voice assistant, camera/audio. Players can see archetypal photos, but also their own photos of the species.

This can be taken several steps further:
- Invasive bounty: Reward players through gamification or possibly monetary rewards by getting them to tag invasive species. Land managers and trusts will then see this through Early Warning system.
- Quests: Scientists or land managers can create quests with rewards for capturing photos of particular species.
- Frontier: On the Pokedex itself, based on what the user has already captured, determine the next 5 things the user might want to capture and make that a quest with rewards.

Could go really crazy with this and actually make a real Pokedex for serious users.

## Soundscapes

Based on insects and birdsong from a particular location, allow the user to listen to what birdsong may sound like in an area. Maybe I'm walking here in Southeastern Pennsylvania during winter, and I just want to hear summer. The app could use data from the region to put together a summer playlist. Maybe there is an app component that allows you to select different regions and listen to them. (This may fit better into the main Wandergrove front end app.)

## Rewilding Kits

Helps people understand how their yard is functioning by capturing a small set of signals about the ground, plants, and animal activity, then translating those signals into clear, practical feedback. 

Instead of abstract scores, users see what parts of their yard are stressed, overly simplified, or underused, along with one or two realistic actions they can take—such as leaving certain areas undisturbed, changing how often they cut or clear, adding simple natural features, or introducing a short list of locally appropriate plants.

The kit is designed for repeat use: after each round of measurements, users are invited back to check progress, compare changes over time, and receive updated suggestions based on what improved and what didn’t. Over months and seasons, this creates a steady loop of small adjustments that gradually make the yard more resilient, more varied, and better able to support everyday wildlife—without requiring expertise, major expense, or a commitment to “rewilding” as an identity.