// Copy each named let-expression into a separate blank Power Query query.
// Create a Text parameter DataFolder pointing at the absolute data/processed directory.
// Names: Customers, Transactions, Stores. These are curated synthetic CSVs;
// scripts/analyze.py performs the cross-table cleaning and audit before import.

// Customers
let
    Source = Csv.Document(File.Contents(DataFolder & "/customers.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Blanks = Table.ReplaceValue(Headers, "", null, Replacer.ReplaceValue, {"Churn_Flag", "Last_Observed_Purchase", "Days_Since_Last_Purchase"}),
    Typed = Table.TransformColumnTypes(Blanks, {
        {"Customer_ID", type text}, {"Age", Int64.Type}, {"Gender", type text}, {"Region", type text},
        {"Income_Level", type text}, {"Membership_Since", type date}, {"Preferred_Channel", type text},
        {"Age_Group", type text}, {"Loyalty_Tier", type text}, {"Points_Earned", Int64.Type}, {"Points_Redeemed", Int64.Type},
        {"Last_Observed_Purchase", type date}, {"Churn_Flag", Int64.Type}, {"Churn_Status", type text},
        {"Days_Since_Last_Purchase", Int64.Type}, {"Membership_Years", type number}, {"Purchase_Count", Int64.Type},
        {"Purchase_Tier", type text}, {"Repeat_Customer", Int64.Type}, {"Total_Spend", type number},
        {"Membership_Spend_Proxy", type number}, {"Value_Segment", type text}
    }, "en-US")
in
    Typed

// Transactions
let
    Source = Csv.Document(File.Contents(DataFolder & "/transactions.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {
        {"Transaction_ID", type text}, {"Customer_ID", type text}, {"Store_ID", type text},
        {"Product_Category", type text}, {"Transaction_Date", type date}, {"Amount", type number},
        {"Promotion_Applied", type text}, {"Transaction_Year", Int64.Type}, {"Transaction_Month", type text},
        {"Store_Type", type text}, {"Store_Region", type text}, {"Opening_Year", Int64.Type}
    }, "en-US")
in
    Typed

// Stores
let
    Source = Csv.Document(File.Contents(DataFolder & "/stores.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {
        {"Store_ID", type text}, {"Store_Type", type text}, {"Region", type text}, {"Opening_Year", Int64.Type}
    }, "en-US")
in
    Typed
