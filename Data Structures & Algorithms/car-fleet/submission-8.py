class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        L = []

        for i in range(len(position)):
            L.append([position[i], speed[i]])

        L.sort(reverse=True)
        Fleet = 0
        prevTime = 0

        for x in L:
            a1 = (target - x[0]) / x[1]

            if a1 > prevTime:
                Fleet += 1
                prevTime = a1

        return Fleet


