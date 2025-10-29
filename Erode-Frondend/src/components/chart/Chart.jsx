import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";

/**
 * Component: Chart
 * Author: Michael Tamatey
 * Date: 2025-10-28
 *
 * Purpose:
 * This component visualizes hydrometric daily flow data in a responsive line chart format.
 * It is used within the StationDetail component to provide users with a clear time-series
 * representation of water discharge values for the selected station and year.
 *
 * Responsibilities:
 * - Receives a dataset where each object includes a "date" and "flow" property.
 * - Displays fallback text when no valid flow data is available.
 * - Uses Recharts library for chart rendering with tooltips and axis labels.
 *
 * Props:
 * - data: Array of objects representing daily flow measurements for a station.
 *
 * Context:
 * Part of the Erode AI hydrometric data viewer challenge to visualize water resource data.
 */

const Chart = ({ data }) => {
  if (!data || data.length === 0) return <p>No flow data available</p>;

  return (
    <div style={{ width: "100%", height: 300 }}>
      <ResponsiveContainer>
        <LineChart data={data}>
          <XAxis dataKey="date" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="flow" stroke="#4F46E5" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default Chart;
