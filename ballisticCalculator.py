import math as m
state = 0
substate = 0

#t.setup(width=0.75,height=0.9,startx=None,starty=None)

grav = 1
drag = 0.99

#initVel = 240
#initAngle = 28.13

def inputVelocity():
    initVel = input("\nPowder Charges: ")
    match initVel:
        case "default":
            initVel = 240
        case _:
            initVel = 40 * int(initVel)
    return initVel

def inputAngle():
    initAngle = input("Firing Angle: ")
    match initAngle:
        case "default":
            initAngle = 30
        case _:
            initAngle = float(initAngle)
    return initAngle

def inputDistance():
    initDist = input("Desired Distance: ")
    match initDist:
        case "default":
            initDist = 500
        case _:
            initDist = float(initDist)
    return initDist

def inputHeight():
    initHeight = input("Height Differential (Cannon height - Target height): ")
    match initHeight:
        case "default":
            initHeight = 0
        case _:
            initHeight = float(initHeight)
    return initHeight

def inputInaccuracy():
    initInacc = input("Acceptible inaccuracy: ")
    match initInacc:
        case "default":
            initInacc = 5
        case _:
            initInacc = float(initInacc)
    return initInacc

def helpFunc():
    print("\nAvailable Commands:")
    for i in range(len(commandList)):
        print(commandList[i])
    
commandList = ["find dist from angle","find dist from coords","find pitch","find yaw"]
print("Ballistics Calculator")
print("\nTo see available commands, type 'help'.")

while True:
    if state == 0:
        command = input("\nPlease enter a command: ")
        match command:
            case "find dist from angle":
                state = 1
            case "find pitch":
                state = 2
            case "find yaw":
                state = 3
            case "find dist from coords":
                state = 4
            case "help":
                helpFunc()
            case _:
                print("Unknown Command")
    
    elif state == 1:
        initVel = inputVelocity()
        initAngle = inputAngle()

        height = 0.5
        dist = 0

        vertVel = initVel * m.sin(m.radians(initAngle))
        horiVel = initVel * m.sin(m.radians(90-initAngle))

        while height > 0:

            dist += horiVel/20
            horiVel = horiVel * drag
            
            height += vertVel/20
            vertVel = vertVel * 0.99 - grav

        print("\nCalculation Results:")
        print("Muzzle Velocity: " + str(initVel) + " m/s")
        print("Firing Angle: " + str(initAngle) + " degrees")
        print("Travelled Distance: " + str(round(dist,1)) + " meters")

        state = 0

    elif state == 2:
        initVel = inputVelocity()
        initDist = inputDistance()
        initHeight = inputHeight()
        inaccuracy = inputInaccuracy()



        if initHeight >= 0:
            substate = 1
        else:
            substate = 2
            
        if substate == 1:
            
            testDict = {}
            testList = []
            resultList = []
            
            for i in range(270):

                height = initHeight + 0.5
                dist = 0
                
                vertVel = initVel * m.sin(m.radians(i/3))
                horiVel = initVel * m.sin(m.radians(90-(i/3)))
                
                while height > 0:

                    dist += horiVel/20
                    horiVel = horiVel * drag
                    
                    height += vertVel/20
                    vertVel = vertVel * 0.99 - grav

                testDict[i] = dist
                testList.append(dist)
            closest = 0
            for i in range(len(testList)):
                if abs(initDist - testDict.get(closest)) > abs(initDist - testList[i]):
                    closest = i
                if abs(initDist - testList[i]) < inaccuracy:
                    #print("appending " + str(i/3) + " " + str(testList[i]))
                    resultList.append(i)

            print("\nClosest Pitch Angle: " + str(round(closest/3,2)) + " degrees (" + str(round(testDict.get(closest),1)) + " meters)" )
            print("\nValues within acceptible inaccuracy:")
            if len(resultList) > 0:
                for i in range(len(resultList)):
                    print(str(round(resultList[i]/3,2)) + " degrees (" + str(round(testDict.get(resultList[i]),1)) + " meters)")
            else:
                print("No values found.")

            state = 0
            substate = 0
                
        elif substate == 2:

            testDict1 = {}
            testList1 = []

            testDict2 = {}
            testList2 = []

            resultList1 = []
            resultList2 = []
        
            for i in range(270):
                
                testFlag = True
                height = initHeight - 0.5
                dist = 0
                
                vertVel = initVel * m.sin(m.radians(i/3))
                horiVel = initVel * m.sin(m.radians(90-i/3))
                
                while height < 0 and testFlag:
                    #print(height)

                    dist += horiVel/20
                    horiVel = horiVel * drag
                    
                    height += vertVel/20
                    vertVel = vertVel * 0.99 - grav

                    if height < initHeight:
                        testFlag = False
                    if dist > initDist + inaccuracy:
                        testFlag = False
                    
                if testFlag:
                    testDict1[i] = dist
                    testList1.append(dist)
                    if abs(initDist - dist) < inaccuracy:
                        resultList1.append(i)

            for i in range(270):

                height = initHeight - 0.5
                dist = 0
                
                vertVel = initVel * m.sin(m.radians(i/3))
                horiVel = initVel * m.sin(m.radians(90-(i/3)))
                
                testFlag = True
                heightFlag = True

                while heightFlag:
                    
                    dist += horiVel/20
                    horiVel = horiVel * drag
                    
                    height += vertVel/20
                    vertVel = vertVel * 0.99 - grav

                    if height < initHeight:
                        testFlag = False
                    if dist > initDist + inaccuracy:
                        testFlag = False

                    if height < initHeight:
                        break
                    
                    if height > 0 and heightFlag:
                        heightFlag = False
                
                while height > 0 and not heightFlag:

                    dist += horiVel/20
                    horiVel = horiVel * drag
                    
                    height += vertVel/20
                    vertVel = vertVel * 0.99 - grav

                    if height < initHeight:
                        testFlag = False
                    if dist > initDist + inaccuracy:
                        testFlag = False

                    if height < initHeight:
                        break
                        
                if testFlag:
                    testDict2[i] = dist
                    testList2.append(dist)
                    if abs(initDist - dist) < inaccuracy:
                        resultList2.append(i)
            '''      
            correctDict = 0
            closest = 0
            for i in range(len(testList1)):
                if abs(initDist - testDict1.get(closest)) > abs(initDist - testList1[i]):
                    closest = i
                    correctDict = 1
            for i in range(len(testList2)):
                if abs(initDist - testDict2.get(closest)) > abs(initDist - testList1[2]):
                    closest = i
                    correctDict = 2
    
                #if abs(initDist - testList[i]) < inaccuracy:
                    #print("appending " + str(i/3) + " " + str(testList[i]))
                    #resultList.append(i)

            if correctDict == 1:
                print("\nClosest Pitch Angle: " + str(round(closest/3,2)) + " degrees (" + str(round(testDict1.get(closest),1)) + " meters)" )
            else:
                print("\nClosest Pitch Angle: " + str(round(closest/3,2)) + " degrees (" + str(round(testDict2.get(closest),1)) + " meters)" )
            '''
            print("\nValues within acceptible inaccuracy:")
            print("\nDirect:")
            if len(resultList1) > 0:
                for i in range(len(resultList1)):
                    print(str(round(resultList1[i]/3,2)) + " degrees (" + str(round(testDict1.get(resultList1[i]),1)) + " meters)")
            else:
                print("No values found.")
            print("\nLobbed:")
            if len(resultList2) > 0:
                for i in range(len(resultList2)):
                    print(str(round(resultList2[i]/3,2)) + " degrees (" + str(round(testDict2.get(resultList2[i]),1)) + " meters)")
            else:
                print("No values found.")

            state = 0

    elif state == 3:
        cannCoordX = int(input("\nCannon X Coordinate: "))
        cannCoordY = int(input("Cannon Y Coordinate: "))

        targCoordX = int(input("\nTarget X Coordinate: "))
        targCoordY = int(input("Target Y Coordinate: "))

        xDiff = targCoordX - cannCoordX
        yDiff = targCoordY - cannCoordY

        finalYaw = round(-m.degrees(m.atan2(xDiff,yDiff)),2)

        print("\nYaw angle is " + str(finalYaw) + " or " + str(360+finalYaw))

        state = 0

    elif state == 4:
        cannCoordX = int(input("\nCannon X Coordinate: "))
        cannCoordY = int(input("Cannon Y Coordinate: "))

        targCoordX = int(input("\nTarget X Coordinate: "))
        targCoordY = int(input("Target Y Coordinate: "))

        xDiff = targCoordX - cannCoordX
        yDiff = targCoordY - cannCoordY
        
        print("\nYour distance is " + str(round(m.sqrt(xDiff ** 2 + yDiff ** 2),1)) + " meters")

        state = 0
