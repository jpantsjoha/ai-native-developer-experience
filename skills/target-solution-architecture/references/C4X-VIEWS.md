# C4 views as text (C4X)

The TSA's diagrams are text, kept beside it in `docs/tsa/diagrams/`, so a pull request shows
an architecture change as a diff and an agent can read the target without a picture. C4X is
Mermaid-style C4 (`%%{ c4: container }%%`, `Person`, `System`, `Container`, `ContainerDb`,
`System_Ext`, `System_Boundary`), with a VS Code extension that previews and lays out the
files. Mermaid's own C4 syntax, Structurizr DSL or PlantUML C4 serve the same purpose where
the client already uses one; keep the conventions below whichever you use.

## The four views

| File | View | What it shows |
|---|---|---|
| `02-containers-now.c4x` | Containers today | What is deployed or in build, with gaps inside parts noted in their description, and parts the target needs tagged `missing` with the milestone that closes each |
| `03-containers-target.c4x` | Containers at the target | The same parts plus what the target adds, each new part with the milestone that brings it; discussed options dashed |
| `04-context-target.c4x` | System context at the target | Who uses it, who runs it after handover, and what it depends on |
| `05-operation-target.c4x` | Dynamic view of the target | One user request as numbered steps through the parts in the target view; when a part changes there, change it here |

Figure 1 (the maturity roadmap) and a requirements heat map, where the engagement wants
them, are generated from data rather than drawn in C4.

## Conventions

- `$tags="new"` or `"changed"`: new or changed in this horizon (drawn red).
- `$tags="missing"`: the target needs it and it does not exist yet (light grey, dashed,
  labelled MISSING), with `$release="Due <milestone>"`.
- `$tags="later"`: discussed, not agreed (dashed).
- A relationship label ending in `[new]` is a new flow; ending in `[missing]`, a flow the target needs.
- `%% legend <tag>: <text>` changes a legend label for that diagram only.
- Name each element by intent, with the product in the technology field. A container
  whose name is only a product is a `naming` delta.
- Render the SVGs from the sources in the build and commit both; a check that the SVGs
  match their sources keeps them honest.

## Starter

````text
%%{ c4: container }%%
graph TB

%% TSA figure 2: containers today, with gaps.
%% legend existing: Exists today
%% legend new: Changed or added in this release

Person(user, "<primary user role>", "", "<what they do with the solution>")

System_Boundary(sol, "<solution name>") {
  Container(web, "<front end, by intent>", "<technology>", "<what changed today>", $tags="changed")
  Container(api, "<application services, by intent>", "<technology>", "<gaps within it>")
  ContainerDb(db, "<main data store, by intent>", "<technology>", "<what it holds>")
  Container(gap, "<a part the target needs>", "<likely technology>", "<why>", $tags="missing", $release="Due <milestone>")
}

System_Ext(ext, "<external system or data provider, by intent>", "", "<what the solution uses it for>")

user -->|Uses| web
web -->|Calls| api
api -->|Reads and writes| db
api -->|Reads from| ext
````
