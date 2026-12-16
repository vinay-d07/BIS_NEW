
def leaky_bucket():

    bucket_size = int(input("Enter bucket capacity: "))
    output_rate = int(input("Enter output rate (packets per time unit): "))
    n = int(input("Enter number of time intervals: "))

    bucket = 0
    total_dropped = 0
    total_transmitted = 0

    print("\nTime | Incoming | Accepted | Dropped | Transmitted | Remaining")
    print("-" * 65)

    for time in range(1, n + 1):

        incoming = int(input(f"Enter packets arriving at time {time}: "))

        # Accept packets only if space is available
        available_space = bucket_size - bucket

        accepted = min(incoming, available_space)
        dropped = incoming - accepted

        bucket += accepted
        total_dropped += dropped

        # Transmit packets at fixed output rate
        transmitted = min(bucket, output_rate)

        bucket -= transmitted
        total_transmitted += transmitted

        print(f"{time:4} | {incoming:8} | {accepted:8} | "
              f"{dropped:7} | {transmitted:11} | {bucket:9}")

    # Empty remaining packets
    time = n

    while bucket > 0:

        time += 1

        transmitted = min(bucket, output_rate)

        bucket -= transmitted
        total_transmitted += transmitted

        print(f"{time:4} | {0:8} | {0:8} | {0:7} | "
              f"{transmitted:11} | {bucket:9}")

    print("\nTotal packets transmitted:", total_transmitted)
    print("Total packets dropped:", total_dropped)


# Run the program
leaky_bucket()
