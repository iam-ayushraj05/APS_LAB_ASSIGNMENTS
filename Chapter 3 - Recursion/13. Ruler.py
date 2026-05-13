def draw_ruler(length):
    def draw_interval(center_length):
        if center_length > 0:
            draw_interval(center_length - 1)
            print("-" * center_length)
            draw_interval(center_length - 1)

    print("-" * length, "0")
    draw_interval(length - 1)
    print("-" * length, "1")


if __name__ == "__main__":
    draw_ruler(4)
