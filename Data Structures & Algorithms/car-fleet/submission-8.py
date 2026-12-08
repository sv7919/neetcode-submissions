class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = []
        speed_ind = {}

        # print(target)
        # print(position)
        # print(speed)

        for i, p in enumerate(position):
            speed_ind[p] = i
        position.sort(reverse=True)
        

        for p in position:
            time = (target - p)/speed[speed_ind[p]]
            times.append(time)
            # print(p, speed[speed_ind[p]])
        
        # print(speed_ind)
        # print(times)

        fleets = 1
        lead_time = times[0]
        for t in times[1:]:
            if t > lead_time:
                fleets += 1
                lead_time = t

        # print(fleets)

        return fleets

