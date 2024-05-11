This page contains screenshots from May 11, 2024.

**Table of Contents:**

- [Home page](#home-page)
- [Tree preview](#tree-preview)
- [Details page](#details-page)
- [Edit tree page](#edit-tree-page)


## Home page

The home page is very simple, shows the map full screen and lets the user explore the are by clicking trees and using the search bar in the header.  The map center and initial zoom are configured in the app and are same for all users.  However, the map state is saved in the browser, so next time the user opens the app, they see the map as they left it.

We use clustering to avoid showing too many markers.

On mobile devices, we don't show the zoom buttons (+/-), as the user knows that all mobile apps use the pinch gesture to change zoom.

![home](https://github.com/umonkey/treemap/assets/16797/1a49d107-3ad0-4317-91b3-d60c0eb5950e)


## Tree preview

After a tree marker is clicked, a preview pane is shown with basic details for that tree.  On desktop, it is shown as a right sidebar, and contains some buttons with available tree actions.  On phones, the bar is shown in the bottom half of the screen, with the toolbar buttons using the common mobile UI style, with the most used button being a little bigger.

![tree-preview](https://github.com/umonkey/treemap/assets/16797/0f4c4a74-18d2-409c-a934-bdc8ac49c994)


## Details page

This page shows all available information for a tree.  The page contains the last uploaded photo, a smaller map (not full screen this time), a photo gallery, a comment section and a toolbar with available actions.  The map contains a marker highlighting the current tree, and markers with all other trees, so the user can quickly switch between them.

The most typical action for this page is uploading new photos, so the main button is the one to add a new photo.

![details](https://github.com/umonkey/treemap/assets/16797/f5867fac-ca43-4f33-8873-ad5b3e767235)

For galleries, [lightGallery](https://www.lightgalleryjs.com/) is used, which lets the mobile user swipe the photos.

![gallery](https://github.com/umonkey/treemap/assets/16797/7b33a20e-b902-424a-8b72-c4b0c61b05cc)


## Edit tree page

This page contains a form to edit all numeric and textual parameters of a tree: species name, notes, height, crown diameter, circumference.  The circumference can be entered in both meters and centimeters (integer values higher than 3 are considered centimeters), which makes it quicker to enter on phones.

![edit](https://github.com/umonkey/treemap/assets/16797/82fb255c-fb0d-4784-b39f-3980314773e1)
