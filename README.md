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

This systems takes REST API requests and returns data back from the DB.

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
