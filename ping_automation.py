
import subprocess
import re

# Step 1: Define ping command
command = ["ping", "-c", "5", "8.8.8.8"]

try:
    # Step 2: Execute ping command
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=15
    )

    output = result.stdout

    print("PING OUTPUT:")
    print(output)

    # Step 3: Check command execution
    if result.returncode != 0:
        print("PING COMMAND FAILED")
        print(result.stderr)

    else:
        # Step 4: Extract packet statistics
        packet_match = re.search(
            r"(\d+) packets transmitted, (\d+)(?: packets)? received, ([\d.]+)% packet loss",
            output
        )

        # Step 5: Extract RTT statistics
        rtt_match = re.search(
            r"(?:rtt|round-trip) min/avg/max/(?:mdev|stddev) = ([\d.]+)/([\d.]+)/([\d.]+)/([\d.]+) ms",
            output
        )

        if packet_match and rtt_match:

            transmitted = int(packet_match.group(1))
            received = int(packet_match.group(2))
            packet_loss = float(packet_match.group(3))

            min_rtt = float(rtt_match.group(1))
            avg_rtt = float(rtt_match.group(2))
            max_rtt = float(rtt_match.group(3))
            mdev = float(rtt_match.group(4))

            # Step 6: Print extracted results
            print("\nPING TEST RESULTS")
            print("Transmitted:", transmitted)
            print("Received:", received)
            print("Packet Loss:", packet_loss, "%")
            print("Minimum RTT:", min_rtt, "ms")
            print("Average RTT:", avg_rtt, "ms")
            print("Maximum RTT:", max_rtt, "ms")
            print("MDEV:", mdev, "ms")

            # Step 7: Validate test criteria
            if packet_loss == 0 and avg_rtt >= 10:
                print("\nTEST PASS")
            else:
                print("\nTEST FAIL")

        else:
            print("Unable to extract ping statistics")

except subprocess.TimeoutExpired:
    print("PING TEST TIMED OUT")

except FileNotFoundError:
    print("Ping command not found")

except Exception as e:
    print("Unexpected error:", e)
