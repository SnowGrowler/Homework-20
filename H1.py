def myfunction(n):
    for i in range(0, n+1):
        print("First loop")

    j=1
    while(j<=n+1):
        print("Second loop ",j)
        j=j*2

    for i in range(0,100):
        print("Third loop")


def analyze_time_complexity():
    print("Analyzing 'myfunction(n)':\n")

    print("1. First loop: for i in range(0, n+1):")
    print("   - Runs n+1 times --> O(n)")

    print("2. Second loop: while(j <= n+1):")
    print("   - j doubles each time starting from 1, so it runs log₂(n+1) times --> O(log n)")

    print("3. Third loop: for i in range(0, 100):")
    print("   - Runs 100 times --> O(1) (constant)")

    print("\nTotal time complexity: O(n)")
    print("   - O(n) dominates O(log n) and O(1), so overall it's O(n)")

if __name__ == "__main__":
    analyze_time_complexity()