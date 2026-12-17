"""Geography lookups.

Will handle:
- Turning a user's pick (ZIP, city, state, or university) into a list of ZIPs.
- Linking each ZIP to its county and metro area (HUD USPS crosswalk), so
  county/metro data can be attached to ZIPs.
- Rolling ZIP data up to city or state level (population-weighted).
"""
