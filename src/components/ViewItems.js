import React, { useState, useEffect } from 'react';
import './ViewItems.css';

function ViewItems() {
  const [items, setItems] = useState([]);
  const [filter, setFilter] = useState('all');

  const fetchItems = async () => {
    let url = 'http://localhost:5000/items';
    if (filter === 'lost') url += '/lost';
    else if (filter === 'found') url += '/found';

    const res = await fetch(url);
    const data = await res.json();
    setItems(data);
  };

  useEffect(() => {
    fetchItems();
  }, [filter]);

  return (
    <div className="view-container">
      <h2>View Reported Items</h2>
      <select onChange={(e) => setFilter(e.target.value)} value={filter}>
        <option value="all">All</option>
        <option value="lost">Lost</option>
        <option value="found">Found</option>
      </select>

      <div className="items-grid">
        {items.map(item => (
          <div className="item-card" key={item.id}>
            {item.image_url && <img src={item.image_url} alt="Item" />}
            <h3>{item.title}</h3>
            <p><strong>Type:</strong> {item.type}</p>
            <p><strong>Location:</strong> {item.location}</p>
            <p>{item.description}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ViewItems;
