'''
buffonsNeedle.py
Alexander Brown
HW09
'''
import random
import math

def buffonNeedle(numNeedle):
    totalDrops = 0
    hits = 0
    
    for needleTest in range(numNeedle):
        
        ''' Needle Vertical Position '''
        distance = random.uniform(0, 2)
        
        ''' Needle Angle '''
        randAngle = math.radians(random.uniform(0, 180))
        
        if distance <= math.sin(randAngle):
            hits += 1
            totalDrops += 1
        else:
            totalDrops += 1
    
    piApprox = (totalDrops / hits)
    finalPiApprox = f"{piApprox:.4f}"
    return finalPiApprox

def main():
    numNeedle = int(input('Enter number of needles to drop: '))
    pi = buffonNeedle(numNeedle)
    print(f'Pi approximation is {pi}')
    
main()