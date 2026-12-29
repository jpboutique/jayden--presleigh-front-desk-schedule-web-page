# jayden--presleigh-front-desk-schedule-web-page

Front Desk Schedule: a monthly staff calendar page, hosted as a Claude artifact.

- `index.html` is the whole page: calendar, day panel, time-off requests and staff availability.
- Only the artifact's owner can edit. Everyone else gets a read-only view.
- Schedule data is saved in the artifact's Claude storage, not in this repository.
- Each shift on the day page has Copy; another day then shows a Paste button (Ctrl+V or Cmd+V on a computer).
- On phones the calendar shows a month grid with names only; tap a day for times. A Month/List switch keeps the older list layout.

## Team link without signing in

People who open the link without a Claude account can't read the saved data, so the published page carries a copy of the schedule. The owner's page publishes a fresh copy (with Claude's `artifact` capability) about 45 seconds after the owner stops editing, when the owner leaves the page, or when the owner taps "Update team link now". The copy holds only what the team view shows: no time-off notes and no availability.

To publish a new version of the page, build it from the live data so the copy isn't out of date:

```bash
python3 build.py snapshot.json   # writes dist/index.html
```

`snapshot.json` is `{"staff": [...], "days": {...}, "reqs": {...}}`, taken from the artifact's `fd/staff`, `days` and `timeoff` data. `dist/` is not committed.
