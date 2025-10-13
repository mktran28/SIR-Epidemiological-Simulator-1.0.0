"""
final_project_main_program.py 

Mai Khanh Tran & Dorothy Liu
Spring 2025
CS152A Project 10

This program creates a tool with which users can simulate an epidemic and test strategies to alleviate it

To run this program type the following on the commandline: python3 final_project_main_program.py
"""

# Import the necessary modules
import graphicsPlus as gr
import matplotlib.pyplot as plt
import functions as fpf
import classes as fpc

def inputPackage(startButton, exitButton, numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText):
    '''
    Creates a list of texts, entries, and buttons for inputting values
    '''
    # Assign to input_package a list of texts, entries, and buttons for inputting values
    input_package = [startButton, exitButton, numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText]
    return input_package

def optionsAfterStrategy(homePageButton, otherStrategiesButton, redoSimulationButton, downloadButton, homePageText, otherStrategiesText, redoSimulationText, downloadText):
    '''
    Creates a list of texts, entries, and buttons for downloading graphs and choosing next steps after testing strategies
    '''
    # Assign to options_after_strategy a list of texts, entries, and buttons for downloading graphs and choosing next steps after testing strategies
    options_after_strategy = [homePageButton, otherStrategiesButton, redoSimulationButton, downloadButton, homePageText, otherStrategiesText, redoSimulationText, downloadText]
    return options_after_strategy

def strategyPage(startButton, exitButton, homePageButton, otherStrategiesButton, redoSimulationButton, downloadButton, numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText, homePageText, otherStrategiesText, redoSimulationText, downloadText):
    '''
    Combines the lists of texts, entries, and buttons for inputting values, downloading graphs and choosing strategies
    '''
    # Create a list of texts, entries, and buttons for inputting values
    input_package = inputPackage(startButton, exitButton, numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText)
    # Create a list of texts, entries, and buttons for downloading graphs and choosing next steps after testing strategies
    options_after_strategy = optionsAfterStrategy(homePageButton, otherStrategiesButton, redoSimulationButton, downloadButton, homePageText, otherStrategiesText, redoSimulationText, downloadText)
    # Return a combined list
    return input_package, options_after_strategy

def statusQuoPage(strategy1Button, strategy2Button, strategy3Button, downloadButton, strategy1Text, strategy2Text, strategy3Text, downloadText):
    '''
    Creates a list of texts, entries, and buttons for downloading graphs and choosing strategies
    '''
    # Create a list of texts, entries, and buttons for downloading graphs and choosing strategies
    status_quo_package = [strategy1Button, strategy2Button, strategy3Button, downloadButton, strategy1Text, strategy2Text, strategy3Text, downloadText]
    return status_quo_package

def main():
    '''
    The main execution part of the program
    '''
    # Create a screen and set the background
    win = gr.GraphWin('SIR model', 1470, 1000)
    win.setBackground('azure')

    # Create the texts and entries
    titleText = gr.Text(gr.Point(735, 200), "Susceptible-Infectious-Recovered (SIR) Model")
    numDayText = gr.Text(gr.Point(580, 325), "Number of Days")
    numDayEntry = gr.Entry(gr.Point(930, 325), 6)
    numPeopleText = gr.Text(gr.Point(580, 375), "Population Size")
    numPeopleEntry = gr.Entry(gr.Point(930, 375), 6)
    recoverProbText = gr.Text(gr.Point(580, 425), "Probablity of Recovery")
    recoverProbEntry = gr.Entry(gr.Point(930, 425), 6)
    contactRateText = gr.Text(gr.Point(580, 475), "Rate of Contact")
    contactRateEntry = gr.Entry(gr.Point(930, 475), 6)
    startText = gr.Text(gr.Point(735, 625), "Start")
    exitText = gr.Text(gr.Point(735, 700), "Exit")

    statusQuoText = gr.Text(gr.Point(735, 55), "Status Quo")
    strategy1Text = gr.Text(gr.Point(300, 750), "Strategy 1:" + "\n" + "Reduce Infection Rate")
    strategy1Title = gr.Text(gr.Point(735, 100), "Strategy 1:" + "\n" + "Reduce Infection Rate")
    strategy2Text = gr.Text(gr.Point(735, 750), "Strategy 2:" + "\n" + "Increase Recovery Rate")
    strategy2Title = gr.Text(gr.Point(735, 100), "Strategy 2:" + "\n" + "Increase Recovery Rate")
    strategy3Text = gr.Text(gr.Point(1170, 750), "Strategy 3:" + "\n" + "Reduce Susceptible People")
    strategy3Title = gr.Text(gr.Point(735, 100), "Strategy 3:" + "\n" + "Reduce Susceptible People")

    homePageText = gr.Text(gr.Point(350, 800), "Return to Home Page")
    otherStrategiesText = gr.Text(gr.Point(750, 800), "Try Other Strategies")
    redoSimulationText = gr.Text(gr.Point(1150, 800), "Redo This Strategy")
    downloadText = gr.Text(gr.Point(1400, 50), "Download")
    downloadedText = gr.Text(gr.Point(1400, 50), "Check Your" + "\n" + "Folder!")

    # Set the font and size for the texts and entries
    for item in [titleText, numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText, statusQuoText, strategy1Text, strategy1Title, strategy2Text, strategy2Title, strategy3Text, strategy3Title, homePageText, otherStrategiesText, redoSimulationText, downloadText, downloadedText]:
        item.setFace('courier')
    for item in [titleText, statusQuoText, strategy1Title, strategy2Title, strategy3Title]:
        item.setSize(30)
    for item in [numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText]:
        item.setSize(20)
    for item in [homePageText, otherStrategiesText, redoSimulationText, downloadText]:
        item.setSize(18)
    for item in [strategy1Text, strategy2Text, strategy3Text, downloadedText]:
        item.setSize(16)

    # Create the buttons using Block class
    startButton = fpc.Block(win)
    exitButton = fpc.Block(win)
    strategy1Button = fpc.Block(win)
    strategy2Button = fpc.Block(win)
    strategy3Button = fpc.Block(win)
    homePageButton = fpc.Block(win)
    otherStrategiesButton = fpc.Block(win)
    redoSimulationButton = fpc.Block(win)
    downloadButton = fpc.Block(win)

    # Set the positions of the buttons
    startButton.setPosition(735, 625)
    exitButton.setPosition(735, 700)
    downloadButton.dx = 120
    downloadButton.setPosition(1400, 50)
    for item in [strategy1Button, strategy2Button, strategy3Button]:
        item.dx = 250
    strategy1Button.setPosition(300, 750)
    strategy2Button.setPosition(735, 750)
    strategy3Button.setPosition(1170, 750)
    for item in [homePageButton, otherStrategiesButton, redoSimulationButton]:
        item.dx = 300
    homePageButton.setPosition(350, 800)
    otherStrategiesButton.setPosition(750, 800)
    redoSimulationButton.setPosition(1150, 800)

    # Make a list of texts, entries, and buttons
    input_package, options_after_strategy = strategyPage(startButton, exitButton, homePageButton, otherStrategiesButton, redoSimulationButton, downloadButton, numDayText, numDayEntry, numPeopleText, numPeopleEntry, recoverProbText, recoverProbEntry, contactRateText, contactRateEntry, startText, exitText, homePageText, otherStrategiesText, redoSimulationText, downloadText)
    status_quo_package = statusQuoPage(strategy1Button, strategy2Button, strategy3Button, downloadButton, strategy1Text, strategy2Text, strategy3Text, downloadText)

    # Draw the title and texts, entries, and buttons for inputting values
    titleText.draw(win)
    for item in input_package:
        item.draw(win)

    # Set the state to input
    state = "input"

    # Start an infinity loop
    while True: 

        # Get the position of the mouse
        mouse = win.getMouse()

        # If the state is input (i.e., if the user is on the inputting page)
        if state == "input":

            # If the user clicks on the start button
            if startButton.clicked(mouse):

                # Undraw the inputting entries, texts, and buttons
                numDay = int(numDayEntry.getText())
                numPeople = int(numPeopleEntry.getText())
                recoverProb = float(recoverProbEntry.getText())
                contactRate = float(contactRateEntry.getText())

                for item in reversed(input_package):
                    item.undraw()

                titleText.undraw()

                # Draw the new title, graph, texts, entries, and buttons for downloading graphs and choosing strategies
                statusQuoText.draw(win)

                fpf.normalGraph(numDay, numPeople, recoverProb, contactRate)
                normalimg = gr.Image(gr.Point(731, 400), "normal_graph.png")
                normalimg.draw(win)

                for item in status_quo_package:
                    item.draw(win)

                # Update the screen to reflect the changes
                win.update()

                # Set the state to status_quo
                state = "status_quo"

            # If the user clicks on the exit button, update the screen, set the state to exit, and terminate the program
            if exitButton.clicked(mouse):
                
                win.update()
                state = "exit"
        
        # If the state is status_quo (i.e., if the user clicks start)
        if state == "status_quo":

            # If the user clicks on the download button, change the "Download" to "Check Your Folder" text
            if downloadButton.clicked(mouse):

                downloadText.undraw()
                downloadedText.draw(win)

            # If the user clicks on the strategy 1 button, undraw the graphs, title, texts, entries, and buttons for downloading graphs and choosing strategies
            if strategy1Button.clicked(mouse):

                statusQuoText.undraw()
                downloadedText.undraw()

                for item in reversed(status_quo_package):
                    item.undraw()

                normalimg.undraw()

                # Draw the new title, texts, entries, and buttons for inputting new values
                strategy1Title.draw(win)
                startText.setText("Renew")

                for item in input_package:
                    item.draw(win)

                # Store the original contact rate
                contactRate = float(contactRateEntry.getText())
                original_contactRate = contactRate

                # Update the screen to reflect the changes
                win.update()

                # Set the state to strategy_1
                state = "strategy_1"
            
            # If the user clicks on the strategy 2 button, undraw the graphs, title, texts, entries, and buttons for downloading graphs and choosing strategies
            elif strategy2Button.clicked(mouse):
                
                statusQuoText.undraw()
                downloadedText.undraw()

                for item in reversed(status_quo_package):
                    item.undraw()

                normalimg.undraw()

                # Draw the new title, texts, entries, and buttons for inputting new values
                strategy2Title.draw(win)
                startText.setText("Renew")

                for item in input_package:
                    item.draw(win)

                # Store the original recovery probability
                recoverProb = float(recoverProbEntry.getText())
                original_recoverProb = recoverProb

                # Update the screen to reflect the changes
                win.update()

                # Set the state to strategy_2
                state = "strategy_2"

            # If the user clicks on the strategy 3 button, undraw the graphs, title, texts, entries, and buttons for downloading graphs and choosing strategies
            elif strategy3Button.clicked(mouse):
                
                statusQuoText.undraw()
                downloadedText.undraw()

                for item in reversed(status_quo_package):
                    item.undraw()

                normalimg.undraw()

                # Draw the new title, texts, entries, and buttons for inputting new values
                strategy3Title.draw(win)
                startText.setText("Renew")

                for item in input_package:
                    item.draw(win)

                # Store the original number of susceptible people
                numPeople = int(numPeopleEntry.getText())
                original_numPeople = numPeople

                # Update the screen to reflect the changes
                win.update()

                # Set the state to strategy_3
                state = "strategy_3"
        
        # If the user choose a strategy and start a new simulation
        if (state == "strategy_1" or state == "strategy_2" or state == "strategy_3") and startButton.clicked(mouse):
            
            # Get the original number of days of simulations
            numDay = int(numDayEntry.getText())
            
            # Get the statistics corresponding to the chosen strategy
            if state == "strategy_1":
                new_contactRate = float(contactRateEntry.getText())
                recoverProb = float(recoverProbEntry.getText())
                numPeople = int(numPeopleEntry.getText())

            elif state == "strategy_2":
                contactRate = float(contactRateEntry.getText())
                new_recoverProb = float(recoverProbEntry.getText())
                numPeople = int(numPeopleEntry.getText())

            elif state == "strategy_3":
                contactRate = float(contactRateEntry.getText())
                recoverProb = float(recoverProbEntry.getText())
                new_numPeople = int(numPeopleEntry.getText())
            
            # Undraw the texts, entries, and buttons for inputting values
            for item in reversed(input_package):
                item.undraw()

            # Display the graphs demonstrating changes in population composition based on both original and new statistics for the chosen strategy
            if state == "strategy_1":
                fpf.strategy1Graph(numDay, numPeople, recoverProb, contactRate, new_contactRate)
                strategy1img = gr.Image(gr.Point(731, 450), "strategy1_graph.png")
                strategy1img.draw(win)

            elif state == "strategy_2":
                fpf.strategy2Graph(numDay, numPeople, recoverProb, contactRate, new_recoverProb)
                strategy2img = gr.Image(gr.Point(731, 450), "strategy2_graph.png")
                strategy2img.draw(win)

            elif state == "strategy_3":
                fpf.strategy3Graph(numDay, numPeople, recoverProb, contactRate, new_numPeople)
                strategy3img = gr.Image(gr.Point(731, 450), "strategy3_graph.png")
                strategy3img.draw(win)

            # Draw the  texts, entries, and buttons for downloading graphs and choosing next steps after testing a strategy
            for item in options_after_strategy:
                item.draw(win)
        
        # If the user choose a strategy and make a new simulation
        if state == "strategy_1" or state == "strategy_2" or state == "strategy_3":

            # If the user clicks on the download button, change the "Download" to "Check Your Folder" text
            if downloadButton.clicked(mouse):
                    
                downloadText.undraw()
                downloadedText.draw(win)

            # If the user chooses to return to the home page, undraw the graphs, texts, entries, and buttons for downloading graphs and choosing next steps after testing strategies
            if homePageButton.clicked(mouse):
                
                downloadedText.undraw()
                normalimg.undraw()
                for item in reversed(options_after_strategy):
                    item.undraw()

                if state == "strategy_1":
                   strategy1Title.undraw()
                   strategy1img.undraw()

                elif state == "strategy_2":
                   strategy2Title.undraw()
                   strategy2img.undraw()

                elif state == "strategy_3":
                   strategy3Title.undraw()
                   strategy3img.undraw()

                # Draw the title and graphs, texts, entries, and buttons for inputting values
                titleText.draw(win)

                for item in input_package:
                    numDayEntry.setText("")
                    numPeopleEntry.setText("")
                    recoverProbEntry.setText("")
                    contactRateEntry.setText("")
                    startText.setText("Start")
                    item.draw(win)

                # Update the screen to reflect the changes
                win.update()

                # Set the state to input
                state = "input"
            
            # If the user chooses to try other strategies, reset the original values and undraw the graphs, texts, entries, and buttons for downloading graphs and choosing next steps after testing strategies
            elif otherStrategiesButton.clicked(mouse):
                
                downloadedText.undraw()
                for item in reversed(options_after_strategy):
                    item.undraw()

                if state == "strategy_1":
                   strategy1Title.undraw()
                   strategy1img.undraw()
                   contactRateEntry.setText(original_contactRate)

                elif state == "strategy_2":
                   strategy2Title.undraw()
                   strategy2img.undraw()
                   recoverProbEntry.setText(original_recoverProb)

                elif state == "strategy_3":
                   strategy3Title.undraw()
                   strategy3img.undraw()
                   numPeopleEntry.setText(original_numPeople)

                # Draw the title
                statusQuoText.draw(win)

                # Draw the corresponding graph
                fpf.normalGraph(numDay, numPeople, recoverProb, contactRate)
                normalimg = gr.Image(gr.Point(731, 400), "normal_graph.png")
                normalimg.draw(win)

                # Draw the texts, entries, and buttons for downloading graphs and choosing strategies
                for item in status_quo_package:
                    item.draw(win)

                # Update the screen to reflect the changes
                win.update()

                # Set the state to status_quo
                state = "status_quo"

            # If the user chooses to redo the chosen strategy, reset the original values and undraw the graphs, texts, entries, and buttons for downloading graphs and choosing next steps after testing strategies
            elif redoSimulationButton.clicked(mouse):

                downloadedText.undraw()
                for item in reversed(options_after_strategy):
                    item.undraw()

                if state == "strategy_1":
                   strategy1Title.undraw()
                   strategy1img.undraw()
                   contactRateEntry.setText(original_contactRate)
                   strategy1Title.draw(win)
                   win.update()
                   state = "strategy_1"

                elif state == "strategy_2":
                   strategy2Title.undraw()
                   strategy2img.undraw()
                   recoverProbEntry.setText(original_recoverProb)
                   strategy2Title.draw(win)
                   win.update()
                   state = "strategy_2"

                elif state == "strategy_3":
                   strategy3Title.undraw()
                   strategy3img.undraw()
                   numPeopleEntry.setText(original_numPeople)
                   strategy3Title.draw(win)
                   win.update()
                   state = "strategy_3"

                # Draw the texts, entries, and buttons for inputting values
                startText.setText("Renew")

                for item in input_package:
                    item.draw(win)

            # If the user clicks on the exit button, update the screen, set the state to exit, and terminate the program
            elif exitButton.clicked(mouse):
                
                win.update()
                state = "exit"

        # If the state is exit, terminate the program
        if state == "exit":
            break

    # Close the screen
    win.close()
                
if __name__ == "__main__": # Ensure that the program runs only if executed directly
    main()