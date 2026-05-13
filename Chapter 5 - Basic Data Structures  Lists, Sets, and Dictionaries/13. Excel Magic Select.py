def generate_following_values(current_value, sequence_length):
    return list(range(current_value, current_value + sequence_length))


def generate_following_values_for_predefined(predefined_values, current_value, sequence_length):
    start_idx = predefined_values.index(current_value)
    result = []
    for i in range(sequence_length):
        idx = (start_idx + i) % len(predefined_values)
        result.append(predefined_values[idx])
    return result


if __name__ == "__main__":
    print(generate_following_values(1, 7))
    weekdays = ["MONDAY","TUESDAY","WEDNESDAY","THURSDAY","FRIDAY","SATURDAY","SUNDAY"]
    print(generate_following_values_for_predefined(weekdays, "FRIDAY", 8))
