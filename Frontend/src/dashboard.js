import React from "react";

function Dashboard() {
  const data = JSON.parse(localStorage.getItem("result"));

  if (!data) return <p>No data yet</p>;

  return (
    <div>
      <h2>Incident Summary</h2>
      <pre>{data.summary}</pre>

      <h2>Logs</h2>
      {data.logs.map((log, index) => (
        <div key={index} style={{
          border: log.anomaly ? "2px solid red" : "1px solid gray",
          margin: "10px",
          padding: "10px"
        }}>
          <p>{log.message}</p>
          <p>Cluster: {log.cluster}</p>
        </div>
      ))}
    </div>
  );
}

export default Dashboard;
