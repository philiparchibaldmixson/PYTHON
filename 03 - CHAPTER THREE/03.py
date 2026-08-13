import math

# GPS coordinates (latitude, longitude) from www.gps-data-team.com/map/
atlanta   = (33.7490, -84.3880)   # Atlanta, Georgia
charlotte = (35.2271, -80.8431)   # Charlotte, North Carolina
savannah  = (32.0835, -81.0998)   # Savannah, Georgia
orlando   = (28.5383, -81.3792)   # Orlando, Florida

# Great-circle distance formula (Programming Exercise 3.2)
def distance(p1, p2):
    lat1, lon1 = math.radians(p1[0]), math.radians(p1[1])
    lat2, lon2 = math.radians(p2[0]), math.radians(p2[1])
    return 6371.01 * math.acos(
        math.sin(lat1) * math.sin(lat2) +
        math.cos(lat1) * math.cos(lat2) * math.cos(lon1 - lon2)
    )

# Triangle area via Heron's formula (Programming Exercise 2.14)
def triangle_area(a, b, c):
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

# Divide the quadrilateral (Atlanta-Charlotte-Savannah-Orlando)
# into two triangles using the diagonal Atlanta-Savannah:
#   Triangle 1: Atlanta, Charlotte, Savannah
#   Triangle 2: Atlanta, Savannah, Orlando

d_atl_clt = distance(atlanta, charlotte)
d_clt_sav = distance(charlotte, savannah)
d_atl_sav = distance(atlanta, savannah)
d_sav_orl = distance(savannah, orlando)
d_atl_orl = distance(atlanta, orlando)

area1 = triangle_area(d_atl_clt, d_clt_sav, d_atl_sav)
area2 = triangle_area(d_atl_sav, d_sav_orl, d_atl_orl)
total = area1 + area2

print("GPS Coordinates:")
print(f"  Atlanta, GA:       {atlanta}")
print(f"  Charlotte, NC:     {charlotte}")
print(f"  Savannah, GA:      {savannah}")
print(f"  Orlando, FL:       {orlando}")
print()
print("Side lengths (km):")
print(f"  Atlanta  → Charlotte:  {d_atl_clt:.2f}")
print(f"  Charlotte → Savannah:  {d_clt_sav:.2f}")
print(f"  Atlanta  → Savannah:   {d_atl_sav:.2f}  (diagonal)")
print(f"  Savannah → Orlando:    {d_sav_orl:.2f}")
print(f"  Atlanta  → Orlando:    {d_atl_orl:.2f}")
print()
print(f"Triangle 1 area (Atlanta–Charlotte–Savannah): {area1:,.2f} km²")
print(f"Triangle 2 area (Atlanta–Savannah–Orlando):   {area2:,.2f} km²")
print(f"Total enclosed area:                          {total:,.2f} km²")
