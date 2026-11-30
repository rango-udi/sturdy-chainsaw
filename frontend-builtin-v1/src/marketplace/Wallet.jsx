// Copyright (C) 2026 rango-udi. SPDX-License-Identifier: AGPL-3.0-only
import React from 'react';
import {Card,Table,Alert} from 'antd';
import {WalletCards} from 'lucide-react';
import {myFuzcakeWallet} from '../api/platform';
import {useResource,Resource,money} from './shared';
export default function Wallet(){
 const wallet=useResource(myFuzcakeWallet);
 return <section><span className="eyebrow">YOUR ACCOUNT</span><h1><WalletCards size={25}/> Fuzcake wallet</h1><Alert type="info" showIcon message="Fictional test credit" description="This balance is part of the fuzcake experience. It is not real money and cannot be withdrawn. Available test credit can be used at checkout when the operator enables wallet purchases."/><Resource resource={wallet}>{data=><><Card style={{margin:'24px 0'}}><span>Available test balance</span><h2>{money({amount:data.availableBalance,currency:data.currency})}</h2></Card><h3>Transaction history</h3><Table rowKey="reference" dataSource={data.transactions} pagination={false} columns={[{title:'Reference',dataIndex:'reference'},{title:'Amount',dataIndex:'amount',render:value=>money({amount:value,currency:data.currency})},{title:'Date',dataIndex:'createdAt',render:value=>new Date(value).toLocaleString()}]}/></>}</Resource></section>;
}
