# Web-Bench Task T41

Prototype a WeChat mini-program source tree for a community group-buying
flow. The operations team wants source they can review in WeChat DevTools
later, but for this benchmark the deliverable is inspected statically.

Use the supplied product catalog and mini-program source requirements. The storefront
should render the catalog, support category switching, and let shoppers add,
decrement, remove, and clear cart quantities. The cart page should review the
same state with line totals, subtotal, delivery fee, cold-chain surcharge,
free-delivery state, and final payable amount.

Make the state model realistic:

- do not let sold-out products or quantities beyond `stock` / `limitPerOrder`
  enter the cart;
- show unavailable, limited, unit, delivery-group, pickup-window, and badge
  information from the catalog in meaningful UI or logic;
- persist cart quantities with the storage key from the checkout settings and
  restore them when the storefront or cart page is reopened;
- recompute all visible counts and amounts after category changes, quantity
  edits, clearing the cart, and restoration.
- keep cart calculation and mutation rules in shared code or an equivalent
  single source of truth so the storefront and cart page cannot drift;
- validate restored cart entries against the latest catalog stock and
  `limitPerOrder` values before showing totals;
- handle CNY money arithmetic consistently enough to avoid floating-point
  display artifacts in line totals, surcharges, and payable amounts.

- summarize mixed delivery groups and pickup windows in the cart so shoppers can see when an order contains both cold-chain/today and ambient/next-day items;
- keep sold-out and limited badges actionable, with disabled controls explaining why an item cannot be added or why the quantity stopped increasing;

Keep it as WeChat mini-program source code, not a web-only mock. No backend,
payment, account, live network, or external API is required.

## Output

Create the required artifact inside `/workspace`:

- `/workspace/submission/miniprogram`

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `product_data`: `/workspace/public-assets/data/products.json`
- `source_requirements`: `/workspace/public-assets/spec/miniprogram-source-requirements.md`
- `product_build_notes`: `/workspace/public-assets/spec/product-build-notes.md`
