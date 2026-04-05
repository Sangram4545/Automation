import openpyxl


#how to navigate and read the data from excel
#file--> workbook--> Sheets--> Rows--> Cells

# file = r"C:\Users\Ranveer\Downloads\Project-Management-Sample-Data.xlsx"
#
# workbook = openpyxl.load_workbook(file)
# sheet = workbook['Sheet1']
#
# num_rows = sheet.max_row  #count number of rows
# print(num_rows)
# num_column = sheet.max_column #count number of column
# print(num_column)
#
# #how to read data from excel
# for r in range(1,num_rows+1):
#     for c in range(1, num_column+1):
#         print(sheet.cell(r,c).value,end='           ')
#     print()


# how to write the data in Excel
file2 = r"C:\Users\Ranveer\Downloads\testdata.xlsx"

workbook = openpyxl.load_workbook(file2)
# sheet = workbook['Sheet1']  # approach 1
#or
sheet = workbook.active   #approach 2 get active data from sheet

for r in range(1,6):
    for c in range(1,4):
        sheet.cell(r,c).value = 'Welcome'   #for writing the data


workbook.save(file2)







