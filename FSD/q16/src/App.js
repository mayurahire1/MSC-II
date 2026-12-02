import React, { useState } from "react";

function App() {
  const [count, setcount] = useState(0);
  let c = 0;

  return (
    <div>
      <h1>Virtual DOM</h1>

      <h2>Count is: {count}</h2>

      <button onClick={() => setcount(count + 1)}>
        Increment
      </button>

      <button onClick={() => setcount(count - 1)}>
        Decrement
      </button>


      <h1 id="demo">Traditional DOM</h1>

      <button onClick={() => {
        c++;
        document.getElementById("demo").innerHTML = "Traditional Count "+c;
      }}>
        Update
      </button>

    </div>
  );
}

export default App;