import React, { useState } from 'react'
import { Range, MotionLab } from './main'

export default { title: '交互/展厅', parameters: { layout: 'centered' } }
function Input({ value }) {
  const [amount, setAmount] = useState(value)
  return (
    <div style={{ width: 280 }}>
      <Range label="反射强度" value={amount} setValue={setAmount} unit="%" />
    </div>
  )
}
export const Initial = { render: () => <Input value={55} /> }
export const Min = { render: () => <Input value={0} /> }
export const Max = { render: () => <Input value={100} /> }
export const Motion = { render: () => <MotionLab still={false} /> }
export const Reduced = { render: () => <MotionLab still /> }
