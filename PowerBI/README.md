# Customer economics | Power BI source

[![Power BI: channel sales, contribution margins and loss making accounts with individual customer results](../screenshots/Customer_Economics.png)](../screenshots/Customer_Economics.png?raw=true)

Open [the standalone PBIX](Customer_Economics.pbix) in Power BI Desktop to view the revised report with data loaded. The PBIP files below are the original editable source.

Independent simulation by Sreenath Suman. Extract the entire project before opening Clients.pbip in Power BI Desktop with project and enhanced report support. Keep both sibling folders. Select Refresh to load the synthetic snapshot; no service account or external file path is required.

Check for 6 loss accounts and NZ$152,522.54 contribution. The rate divides aggregated amounts rather than averaging percentages.

The imported Clients table embeds a compressed copy of ../economics.csv. For repeat refreshes, create a text parameter named SourcePath pointing to that CSV and replace the query in Advanced Editor with Refresh-from-CSV.pq. Measures.dax is a DAX query for inspecting totals, not a single measure. The four visuals share one table and can cross-filter. Dates used as chart labels are ISO text for chronological sorting.

After changing the source, refresh and reconcile the results before saving a new PBIX. The standalone file does not update automatically.
