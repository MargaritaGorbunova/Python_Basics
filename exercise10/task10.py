import sys

def solve():
    try:
        first_line = sys.stdin.readline().strip()
        if not first_line:
            print("Invalid input")
            return
        
        N, required_time = map(int, first_line.split())
        
        if N <= 0 or required_time <= 0:
            print("Invalid input")
            return
        
        devices = []
        for _ in range(N):
            line = sys.stdin.readline().strip()
            if not line:
                print("Invalid input")
                return
            
            year, cost, work_time = map(int, line.split())
            
            if year <= 0 or cost <= 0 or work_time <= 0:
                print("Invalid input")
                return
            
            devices.append((year, cost, work_time))
        
        if sys.stdin.readline().strip():
            print("Invalid input")
            return
        
        min_cost = float('inf')
        
        for i in range(N):
            for j in range(i + 1, N):
                device1 = devices[i]
                device2 = devices[j]
                
                if device1[0] != device2[0]:
                    continue
                
                if device1[2] + device2[2] == required_time:
                    total_cost = device1[1] + device2[1]
                    if total_cost < min_cost:
                        min_cost = total_cost
        
        if min_cost == float('inf'):
            print("No solution found")
            return
        
        print(min_cost)
        
    except (ValueError, IndexError):
        print("Invalid input")
    except Exception:
        print("Invalid input")

if __name__ == "__main__":
    solve()