-- ======================================================
-- Business Question:
-- What is the total CBM required for each shipment?
-- ======================================================

SELECT

    S.Shipment_ID,

    V.Vehicle_Name,

    S.Quantity,

    V.Vehicle_CBM,

    ROUND(
        S.Quantity * V.Vehicle_CBM,
        2
    ) AS Total_Shipment_CBM

FROM Shipment_Forecast S

INNER JOIN Vehicle_Master V

ON S.Vehicle_ID = V.Vehicle_ID

ORDER BY Total_Shipment_CBM DESC;