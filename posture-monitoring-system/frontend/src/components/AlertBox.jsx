import React from 'react';

function AlertBox({ message }) {
  return (
    <div className="alert-box alert-danger">
      <strong>Alert!</strong> {message}
    </div>
  );
}

export default AlertBox;
