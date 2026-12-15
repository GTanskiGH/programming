# Name: Grant Tanski
# Date: 2026-12-14
# Program: Keep adding until done
# Description: Keep adding inputs until user types done. Prints how many items there are in an unordered list.

pack_list = []

item = str(input("Item (done to stop): "))

while item != "done":
    pack_list.append(item)
    item = str(input("Item (done to stop): "))

print(f"You packed {len(pack_list)} items:")
for i in range(len(pack_list)):
    print(f"- {pack_list[i]}")