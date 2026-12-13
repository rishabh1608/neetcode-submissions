class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        n = len(people)
        i=0
        j=n-1
        c = 0
        while i <= j:
            s = people[i]+people[j]
            if s <= limit:
                i+=1
            c+=1
            j-=1
        
        return c