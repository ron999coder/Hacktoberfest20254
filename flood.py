import heapq

class Solution(object):
    def avoidFlood(self, rains):
        """
        :type rains: List[int]
        :rtype: List[int]
        """
        lake_last_rain = {}     # Map: lake -> last day it rained
        dry_days = []           # Min-heap (indices of days with 0)
        ans = [-1] * len(rains)
        
        for i, lake in enumerate(rains):
            if lake == 0:
                # dry day; we'll assign later which lake to dry
                heapq.heappush(dry_days, i)
                ans[i] = 1  # placeholder (in case it’s unused)
            else:
                # It's raining on lake
                if lake in lake_last_rain:
                    # Find a dry day after the last time this lake got rain
                    found = False
                    new_dry_days = []
                    
                    while dry_days:
                        dry_index = heapq.heappop(dry_days)
                        if dry_index > lake_last_rain[lake]:
                            # use this day to dry the lake
                            ans[dry_index] = lake
                            found = True
                            break
                        else:
                            new_dry_days.append(dry_index)
                    
                    # push back all unused dry days
                    for d in new_dry_days:
                        heapq.heappush(dry_days, d)
                    
                    if not found:
                        # no valid dry day → flood
                        return []
                
                # Mark current lake as full (rained today)
                lake_last_rain[lake] = i
                ans[i] = -1
        
        return ans
