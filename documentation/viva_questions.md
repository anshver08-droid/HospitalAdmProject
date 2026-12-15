# Hospital Admissions and Bed Occupancy Dashboard — Viva Preparation

## Short project explanation
Hospital Admissions and Bed Occupancy Dashboard is a hospital operations analytics dashboard. It uses synthetic admission and bed-occupancy records to calculate admission volume, average length of stay, occupancy percentage, department comparisons, and daily trends. Users can filter the dashboard, search admission rows, export CSV data, and test a simple additional-bed scenario.

## 25 viva questions and answers

1. **What is Hospital Admissions and Bed Occupancy Dashboard?**  
   Hospital Admissions and Bed Occupancy Dashboard is a dashboard for analyzing hospital patient flow and bed-capacity indicators.

2. **What is the main objective?**  
   To summarize admission patterns, length of stay, and bed occupancy in one interactive interface.

3. **What is data analytics?**  
   It is the process of examining data to find useful patterns, summaries, and insights.

4. **Which programming language is used?**  
   Python is used for data calculations and the backend API. JavaScript is used for browser interactions.

5. **Why is Pandas used?**  
   Pandas provides DataFrames and functions for reading, filtering, grouping, and aggregating tabular data.

6. **Why is NumPy used?**  
   NumPy provides efficient numerical operations, including array calculations and conditional calculations.

7. **What is FastAPI?**  
   FastAPI is a Python framework used to create HTTP APIs.

8. **What is an API endpoint?**  
   It is a URL that performs a defined operation or returns a particular set of data.

9. **What is bed occupancy percentage?**  
   It is occupied bed-days divided by available licensed bed-days, multiplied by 100.

10. **What is ALOS?**  
    Average Length of Stay; in this project it is the mean calendar length of stay for completed admissions.

11. **Why are open admissions excluded from completed ALOS?**  
    Their final discharge duration is not yet known, so including them as completed stays could distort the average.

12. **What is a bed-day?**  
    One bed occupied or available for one day, depending on whether it is an occupied or available bed-day.

13. **What is exploratory data analysis?**  
    It is the initial examination of data using summaries and visualizations to understand its structure and patterns.

14. **Why use a line chart for occupancy over time?**  
    A line chart makes changes and trends across dates easier to observe.

15. **Why use a donut chart for admission mix?**  
    It shows how the total admission count is divided among admission categories.

16. **What does the department comparison show?**  
    It compares department occupancy, admission count, and average stay.

17. **What does the 85% threshold mean?**  
    It is a project-defined capacity-watch threshold used to flag dates for further review.

18. **What is the capacity what-if simulator?**  
    It recalculates occupancy after adding a selected number of hypothetical beds while keeping observed demand constant.

19. **Is the what-if simulator a forecast?**  
    No. It is a simple scenario calculation, not a predictive model.

20. **Why is the dataset described as synthetic?**  
    The supplied data is generated sample data and should not be interpreted as real patient records.

21. **What is data filtering?**  
    Filtering selects rows that match criteria such as a department or month.

22. **What is the purpose of CSV export?**  
    It allows users to save the currently displayed records or summary for further analysis.

23. **What is responsive design?**  
    It means the interface adapts to different screen sizes, including mobile and desktop.

24. **How is the project deployed?**  
    The static dashboard is served from the public folder and the FastAPI backend is exposed through a Vercel Python function.

25. **What are the limitations?**  
    The data is synthetic, the analysis is descriptive, and the capacity scenario does not model staffing, patient acuity, or changing demand.

## Two-minute presentation script
Good morning. My project is Hospital Admissions and Bed Occupancy Dashboard, a Hospital Flow and Capacity Intelligence dashboard. The purpose of this project is to make hospital admission and bed-occupancy information easier to explore. The application uses a synthetic dataset containing admission-level and daily occupancy records. I used Python, Pandas, and NumPy for calculations, FastAPI to provide the backend API, and HTML, CSS, JavaScript, and Plotly for the interactive dashboard. The overview displays total admissions, occupancy percentage, average length of stay, and capacity-watch days. Users can view daily occupancy trends, compare departments, inspect the admission-type distribution, and search admission records. I also added a capacity what-if simulator. It shows how the occupancy percentage would change if extra beds were available, assuming demand remains constant. This is a scenario calculation, not a forecast. The main limitation is that the dataset is synthetic, so the results are for academic demonstration and not real hospital decision-making. Thank you.
