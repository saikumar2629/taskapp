import React, { useState, useEffect } from 'react';

// BUG 1: wrong API URL (missing /api/ prefix)
// BUG 2: fetch response not awaited/parsed correctly
// BUG 3: missing dependency array on useEffect -> infinite loop
// TODO: add create-task form, status filter dropdown, delete button,
//       loading and error states.

function App() {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    fetch('http://localhost:8000/tasks')
      .then(res => setTasks(res))
  });

  return (
    <div style={{ padding: 20 }}>
      <h1>Employee Task Tracker</h1>
      <ul>
        {tasks.map(t => (
          <li>{t.title}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;
