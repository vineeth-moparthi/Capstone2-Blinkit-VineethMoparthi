## E2. Explainer (For a Dark-Store Manager)

**What "84% compliance" means:** Out of every 100 delivered orders, roughly 84 reach the customer's doorstep within our 10-minute promise (`<= 10.0` minutes) and 16 arrive late. Because our regional target is 90%, we are missing the promise on about 6 extra orders per 100.

**Why an average under 8 minutes does not answer the promise:** Our overall average delivery time is 7.68 minutes, which sounds comfortably fast. However, averages hide slow outliers. Many quick 5-to-6-minute daytime deliveries pull the average down, masking the 3,113 late orders (over 10 minutes) clustered in Evening hours (19:00–21:59), Whitefield, and Mumbai Fruits & Vegetables. Customers experience whether *their* order beat 10 minutes, not the network average.

**What a 95% confidence interval tells you:** Think of it as a "plausible range" for the true delay between two groups after accounting for normal day-to-day randomness. If the range stays completely above zero—like Evening versus other hours (`+2.00` to `+2.15` minutes slower)—the bottleneck is real. If the range crosses zero—like Ice Cream outside Evening (`-0.25` to `+0.02` minutes)—the difference is just noise, so no store fix is needed.
