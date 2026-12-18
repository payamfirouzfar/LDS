# Computer-Sales Data Warehouse Project

<p align="center">
  <img src="https://payamfirouzfar.github.io/assets/data-warehouse-pipeline.svg" alt="LDS custom 3D project illustration" width="100%" />
</p>


This repository contains a university data-warehousing project built around computer-sales data. It combines data preparation in Python with Microsoft SQL Server Integration Services, SQL Server Analysis Services, and Power BI artifacts.

## What the project contains

- Python scripts for reading the source files and preparing time, CPU, GPU, RAM, and geography dimensions
- an SSIS project for the ETL workflow
- an Analysis Services cube and dimension definitions
- Power BI template files for reporting
- the final project report in `LDS_report_5.pdf`

## Repository layout

- `LDS779/LDS_DW_779/` — Python data preparation and warehouse loading work
- `LDS779/LDS_ETL_779/` — the SSIS project and package
- `LDS779/LDS_DC_779/` — the Analysis Services cube, dimensions, and Power BI templates

## Before running

This repository preserves the original academic project files. The Python scripts contain local Windows paths and expect source CSV files that are not included. Update those paths and provide equivalent source data before running them.

The Microsoft project files also require compatible versions of Visual Studio, SQL Server Data Tools, SSIS, and Analysis Services. Power BI Desktop is needed to open the `.pbit` templates.

## Note

This is an educational project snapshot, not a portable deployment package. The report is the best starting point for understanding the intended warehouse and analysis.
