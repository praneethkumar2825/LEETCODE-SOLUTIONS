class Solution:
    def minNumberOfHours(self, initialEnergy: int, initialExperience: int,
                          energy: List[int], experience: List[int]) -> int:
        hours = 0

        # Energy must be strictly greater than total energy needed
        total_energy = sum(energy)

        if initialEnergy <= total_energy:
            hours += total_energy - initialEnergy + 1

        # Experience must be greater before every fight
        current_exp = initialExperience

        for exp in experience:
            if current_exp <= exp:
                needed = exp - current_exp + 1
                hours += needed
                current_exp += needed

            current_exp += exp

        return hours
