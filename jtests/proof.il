attribute \generator "Amaranth"
attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:7"
attribute \top 1
module \miter

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:9"
  wire width 1 \q

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:9"
  wire width 2 \ref

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 \quorum

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 2 \level

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 \fatal

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 6 input 0  \lanes

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 3 input 1  \valid

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 input 2  \permit

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 6 input 3  \voter_fault

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 13 input 4  \flip

  attribute \src "/home/agent/.local/lib/python3.12/site-packages/amaranth/hdl/_ir.py:283"
  wire width 1 input 5  \clk

  attribute \src "/home/agent/.local/lib/python3.12/site-packages/amaranth/hdl/_ir.py:283"
  wire width 1 input 6  \rst

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:5"
  wire width 1 output 7  \bad

  wire width 1 $1

  wire width 1 $2

  wire width 2 $3

  wire width 1 $4

  wire width 1 $5

  wire width 3 $6

  wire width 1 $7

  wire width 1 $8

  wire width 4 $9

  wire width 1 $10

  wire width 1 $11

  wire width 1 $12

  wire width 2 $13

  wire width 1 $14

  wire width 1 $15

  wire width 3 $16

  wire width 1 $17

  wire width 1 $18

  wire width 4 $19

  wire width 1 $20

  wire width 1 $21

  wire width 1 $22

  wire width 2 $23

  wire width 1 $24

  wire width 1 $25

  wire width 3 $26

  wire width 1 $27

  wire width 1 $28

  wire width 4 $29

  wire width 1 $30

  wire width 1 $31

  wire width 1 $32

  wire width 2 $33

  wire width 1 $34

  wire width 1 $35

  wire width 3 $36

  wire width 1 $37

  wire width 1 $38

  wire width 4 $39

  wire width 1 $40

  wire width 1 $41

  wire width 1 $42

  wire width 2 $43

  wire width 1 $44

  wire width 3 $45

  wire width 1 $46

  wire width 4 $47

  wire width 1 $48

  wire width 1 $49

  wire width 1 $50

  wire width 1 $51

  wire width 2 $52

  wire width 1 $53

  wire width 1 $54

  wire width 1 $55

  wire width 1 $56

  wire width 1 $57

  wire width 1 $58

  wire width 1 $59

  wire width 1 $60

  wire width 1 $61

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:7"
  cell \miter.x \x
    connect \lanes \lanes [5:0]
    connect \valid \valid [2:0]
    connect \permit \permit [0]
    connect \voter_fault \voter_fault [5:0]
    connect \flip \flip [12:0]
    connect \clk \clk [0]
    connect \rst \rst [0]
    connect \fatal \fatal [0]
    connect \quorum \quorum [0]
    connect \level \level [1:0]
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $62
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B {  }
    connect \Y $1
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $63
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $1 [0]
    connect \Y $2
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $64
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 0
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A {  }
    connect \B $2 [0]
    connect \Y $3
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $65
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B {  }
    connect \Y $4
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $66
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $4 [0]
    connect \Y $5
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $67
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $3 [1:0]
    connect \B $5 [0]
    connect \Y $6
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $68
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B {  }
    connect \Y $7
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $69
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $7 [0]
    connect \Y $8
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $70
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 4
    connect \A $6 [2:0]
    connect \B $8 [0]
    connect \Y $9
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:12"
  cell $ge $71
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $9 [3:0]
    connect \B 2'10
    connect \Y $10
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $72
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B 1'1
    connect \Y $11
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $73
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $11 [0]
    connect \Y $12
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $74
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 0
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A {  }
    connect \B $12 [0]
    connect \Y $13
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $75
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B 1'1
    connect \Y $14
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $76
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $14 [0]
    connect \Y $15
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $77
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $13 [1:0]
    connect \B $15 [0]
    connect \Y $16
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $78
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B 1'1
    connect \Y $17
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $79
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $17 [0]
    connect \Y $18
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $80
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 4
    connect \A $16 [2:0]
    connect \B $18 [0]
    connect \Y $19
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:12"
  cell $ge $81
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $19 [3:0]
    connect \B 2'10
    connect \Y $20
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $82
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B 2'10
    connect \Y $21
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $83
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $21 [0]
    connect \Y $22
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $84
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 0
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A {  }
    connect \B $22 [0]
    connect \Y $23
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $85
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B 2'10
    connect \Y $24
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $86
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $24 [0]
    connect \Y $25
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $87
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $23 [1:0]
    connect \B $25 [0]
    connect \Y $26
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $88
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B 2'10
    connect \Y $27
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $89
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $27 [0]
    connect \Y $28
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $90
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 4
    connect \A $26 [2:0]
    connect \B $28 [0]
    connect \Y $29
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:12"
  cell $ge $91
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $29 [3:0]
    connect \B 2'10
    connect \Y $30
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $92
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B 2'11
    connect \Y $31
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $93
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $31 [0]
    connect \Y $32
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $94
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 0
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A {  }
    connect \B $32 [0]
    connect \Y $33
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $95
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B 2'11
    connect \Y $34
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $96
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $34 [0]
    connect \Y $35
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $97
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $33 [1:0]
    connect \B $35 [0]
    connect \Y $36
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $eq $98
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B 2'11
    connect \Y $37
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $and $99
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $37 [0]
    connect \Y $38
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:11"
  cell $add $100
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 4
    connect \A $36 [2:0]
    connect \B $38 [0]
    connect \Y $39
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:12"
  cell $ge $101
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $39 [3:0]
    connect \B 2'10
    connect \Y $40
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $ne $102
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \quorum [0]
    connect \B \q [0]
    connect \Y $41
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:13"
  cell $ne $103
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \voter_fault [1:0]
    connect \B {  }
    connect \Y $42
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:13"
  cell $add $104
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 0
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A {  }
    connect \B $42 [0]
    connect \Y $43
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:13"
  cell $ne $105
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \voter_fault [3:2]
    connect \B {  }
    connect \Y $44
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:13"
  cell $add $106
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $43 [1:0]
    connect \B $44 [0]
    connect \Y $45
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:13"
  cell $ne $107
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \voter_fault [5:4]
    connect \B {  }
    connect \Y $46
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:13"
  cell $add $108
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 4
    connect \A $45 [2:0]
    connect \B $46 [0]
    connect \Y $47
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $le $109
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $47 [3:0]
    connect \B 1'1
    connect \Y $48
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $and $110
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \q [0]
    connect \B \permit [0]
    connect \Y $49
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $not $111
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \fatal [0]
    connect \Y $50
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $and $112
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $49 [0]
    connect \B $50 [0]
    connect \Y $51
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $mux $113
    parameter \WIDTH 2
    connect \S $51 [0]
    connect \A 2'00
    connect \B \ref [1:0]
    connect \Y $52
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $ne $114
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \level [1:0]
    connect \B $52 [1:0]
    connect \Y $53
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $and $115
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $48 [0]
    connect \B $53 [0]
    connect \Y $54
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $or $116
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $41 [0]
    connect \B $54 [0]
    connect \Y $55
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $not $117
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \permit [0]
    connect \Y $56
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $not $118
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \q [0]
    connect \Y $57
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $or $119
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $56 [0]
    connect \B $57 [0]
    connect \Y $58
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $or $120
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $58 [0]
    connect \B \fatal [0]
    connect \Y $59
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $ne $121
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A \level [1:0]
    connect \B {  }
    connect \Y $60
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $and $122
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $59 [0]
    connect \B $60 [0]
    connect \Y $61
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:14"
  cell $or $123
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $55 [0]
    connect \B $61 [0]
    connect \Y \bad
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:9"
  process $124
    assign \q [0] 1'0
    switch $10 [0]
      case 1'1
        assign \q [0] 1'1
    end
    switch $20 [0]
      case 1'1
        assign \q [0] 1'1
    end
    switch $30 [0]
      case 1'1
        assign \q [0] 1'1
    end
    switch $40 [0]
      case 1'1
        assign \q [0] 1'1
    end
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/formal.py:9"
  process $125
    assign \ref [1:0] 2'00
    switch $10 [0]
      case 1'1
        assign \ref [1:0] 2'00
    end
    switch $20 [0]
      case 1'1
        assign \ref [1:0] 2'01
    end
    switch $30 [0]
      case 1'1
        assign \ref [1:0] 2'10
    end
    switch $40 [0]
      case 1'1
        assign \ref [1:0] 2'11
    end
  end

end

attribute \generator "Amaranth"
attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:16"
module \miter.x

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:18"
  memory width 13 size 256 \rp

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:19"
  wire width 8 \ram_r_addr

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 8 \addr

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:21"
  wire width 13 \raw

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:19"
  wire width 13 \ram_r_data

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:20"
  wire width 8 \ram_w_addr

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:27"
  wire width 4 \syn

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 \corrected

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:30"
  wire width 13 \fixed

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 8 \rd

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:20"
  wire width 1 \ram_w_en

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 \we

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:20"
  wire width 13 \ram_w_data

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 8 \wd

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:46"
  attribute \keep 1
  wire width 2 \vote0

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:46"
  attribute \keep 1
  wire width 2 \vote1

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:46"
  attribute \keep 1
  wire width 2 \vote2

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 \alarm

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 6 input 0  \lanes

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 3 input 1  \valid

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 input 2  \permit

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 6 input 3  \voter_fault

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 13 input 4  \flip

  attribute \src "/home/agent/.local/lib/python3.12/site-packages/amaranth/hdl/_ir.py:283"
  wire width 1 input 5  \clk

  attribute \src "/home/agent/.local/lib/python3.12/site-packages/amaranth/hdl/_ir.py:283"
  wire width 1 input 6  \rst

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 output 7  \fatal

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 1 output 8  \quorum

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:14"
  wire width 2 output 9  \level

  wire width 9 $1

  wire width 1 $2

  wire width 1 $3

  wire width 1 $4

  wire width 1 $5

  wire width 1 $6

  wire width 1 $7

  wire width 1 $8

  wire width 1 $9

  wire width 1 $10

  wire width 1 $11

  wire width 1 $12

  wire width 1 $13

  wire width 1 $14

  wire width 1 $15

  wire width 1 $16

  wire width 1 $17

  wire width 1 $18

  wire width 1 $19

  wire width 1 $20

  wire width 1 $21

  wire width 1 $22

  wire width 1 $23

  wire width 1 $24

  wire width 1 $25

  wire width 1 $26

  wire width 1 $27

  wire width 1 $28

  wire width 1 $29

  wire width 1 $30

  wire width 1 $31

  wire width 1 $32

  wire width 1 $33

  wire width 1 $34

  wire width 1 $35

  wire width 1 $36

  wire width 1 $37

  wire width 1 $38

  wire width 1 $39

  wire width 1 $40

  wire width 1 $41

  wire width 1 $42

  wire width 1 $43

  wire width 1 $44

  wire width 1 $45

  wire width 1 $46

  wire width 1 $47

  wire width 1 $48

  wire width 1 $49

  wire width 1 $50

  wire width 1 $51

  wire width 1 $52

  wire width 1 $53

  wire width 1 $54

  wire width 1 $55

  wire width 1 $56

  wire width 1 $57

  wire width 1 $58

  wire width 1 $59

  wire width 1 $60

  wire width 1 $61

  wire width 1 $62

  wire width 1 $63

  wire width 1 $64

  wire width 1 $65

  wire width 1 $66

  wire width 1 $67

  wire width 1 $68

  wire width 1 $69

  wire width 1 $70

  wire width 1 $71

  wire width 1 $72

  wire width 1 $73

  wire width 1 $74

  wire width 1 $75

  wire width 1 $76

  wire width 1 $77

  wire width 1 $78

  wire width 1 $79

  wire width 1 $80

  wire width 1 $81

  wire width 1 $82

  wire width 1 $83

  wire width 1 $84

  wire width 1 $85

  wire width 1 $86

  wire width 1 $87

  wire width 1 $88

  wire width 1 $89

  wire width 1 $90

  wire width 1 $91

  wire width 1 $92

  wire width 1 $93

  wire width 1 $94

  wire width 1 $95

  wire width 1 $96

  wire width 1 $97

  wire width 1 $98

  wire width 1 $99

  wire width 1 $100

  wire width 1 $101

  wire width 1 $102

  wire width 1 $103

  wire width 1 $104

  wire width 1 $105

  wire width 1 $106

  wire width 1 $107

  wire width 1 $108

  wire width 1 $109

  wire width 1 $110

  wire width 1 $111

  wire width 1 $112

  wire width 1 $113

  wire width 1 $114

  wire width 1 $115

  wire width 1 $116

  wire width 1 $117

  wire width 2 $118

  wire width 2 $119

  wire width 1 $120

  wire width 1 $121

  wire width 1 $122

  wire width 1 $123

  wire width 2 $124

  wire width 1 $125

  wire width 1 $126

  wire width 3 $127

  wire width 1 $128

  wire width 1 $129

  wire width 1 $130

  wire width 1 $131

  wire width 1 $132

  wire width 2 $133

  wire width 1 $134

  wire width 1 $135

  wire width 3 $136

  wire width 1 $137

  wire width 1 $138

  wire width 1 $139

  wire width 1 $140

  wire width 1 $141

  wire width 2 $142

  wire width 1 $143

  wire width 1 $144

  wire width 3 $145

  wire width 1 $146

  wire width 2 $147

  wire width 2 $148

  wire width 2 $149

  wire width 1 $150

  wire width 1 $151

  wire width 1 $152

  wire width 1 $153

  wire width 1 $154

  wire width 1 $155

  wire width 1 $156

  wire width 1 $157

  wire width 1 $158

  wire width 1 $159

  wire width 1 $160

  wire width 2 $161

  wire width 2 $162

  wire width 2 $163

  wire width 2 $164

  wire width 2 $165

  wire width 2 $166

  wire width 1 $167

  wire width 1 $168

  wire width 1 $169

  wire width 1 $170

  wire width 1 $171

  wire width 1 $172

  wire width 1 $173

  wire width 1 $174

  wire width 1 $175

  wire width 1 $176

  wire width 1 $177

  wire width 1 $178

  wire width 1 $179

  wire width 1 $180

  wire width 1 $181

  wire width 1 $182

  wire width 1 $183

  wire width 1 $184

  wire width 1 $185

  wire width 1 $186

  wire width 1 $187

  wire width 1 $188

  wire width 1 $189

  wire width 1 $190

  wire width 1 $191

  wire width 1 $192

  wire width 1 $193

  wire width 1 $194

  wire width 1 $195

  wire width 1 $196

  wire width 1 $197

  wire width 1 $198

  wire width 1 $199

  wire width 1 $200

  wire width 1 $201

  wire width 1 $202

  wire width 1 $203

  wire width 1 $204

  wire width 1 $205

  wire width 1 $206

  wire width 1 $207

  wire width 1 $208

  wire width 1 $209

  wire width 1 $210

  wire width 1 $211

  wire width 1 $212

  wire width 1 $213

  wire width 1 $214

  wire width 1 $215

  wire width 2 $216

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:21"
  cell $add $217
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 0
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 9
    connect \A {  }
    connect \B 1'1
    connect \Y $1
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:21"
  cell $xor $218
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 13
    parameter \B_WIDTH 13
    parameter \Y_WIDTH 13
    connect \A \ram_r_data [12:0]
    connect \B \flip [12:0]
    connect \Y \raw
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $219
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [0]
    connect \B \raw [2]
    connect \Y $2
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $220
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $2 [0]
    connect \B \raw [4]
    connect \Y $3
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $221
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $3 [0]
    connect \B \raw [6]
    connect \Y $4
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $222
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $4 [0]
    connect \B \raw [8]
    connect \Y $5
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $223
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $5 [0]
    connect \B \raw [10]
    connect \Y $6
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $224
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [1]
    connect \B \raw [2]
    connect \Y $7
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $225
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $7 [0]
    connect \B \raw [5]
    connect \Y $8
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $226
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $8 [0]
    connect \B \raw [6]
    connect \Y $9
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $227
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $9 [0]
    connect \B \raw [9]
    connect \Y $10
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $228
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $10 [0]
    connect \B \raw [10]
    connect \Y $11
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $229
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [3]
    connect \B \raw [4]
    connect \Y $12
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $230
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $12 [0]
    connect \B \raw [5]
    connect \Y $13
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $231
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $13 [0]
    connect \B \raw [6]
    connect \Y $14
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $232
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $14 [0]
    connect \B \raw [11]
    connect \Y $15
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $233
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [7]
    connect \B \raw [8]
    connect \Y $16
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $234
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $16 [0]
    connect \B \raw [9]
    connect \Y $17
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $235
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $17 [0]
    connect \B \raw [10]
    connect \Y $18
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $236
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $18 [0]
    connect \B \raw [11]
    connect \Y $19
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $gt $237
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 4
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 4'1100
    connect \Y $20
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $ne $238
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B {  }
    connect \Y $21
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $239
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $22
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $not $240
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $22 [0]
    connect \Y $23
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $and $241
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $21 [0]
    connect \B $23 [0]
    connect \Y $24
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $or $242
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $20 [0]
    connect \B $24 [0]
    connect \Y \fatal
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $243
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $25
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $not $244
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \fatal [0]
    connect \Y $26
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:31"
  cell $and $245
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $25 [0]
    connect \B $26 [0]
    connect \Y \corrected
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $246
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 1'1
    connect \Y $27
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $247
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $28
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $248
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $27 [0]
    connect \B $28 [0]
    connect \Y $29
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $249
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [0]
    connect \B $29 [0]
    connect \Y $30
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $250
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 2'10
    connect \Y $31
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $251
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $32
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $252
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $31 [0]
    connect \B $32 [0]
    connect \Y $33
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $253
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [1]
    connect \B $33 [0]
    connect \Y $34
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $254
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 2'11
    connect \Y $35
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $255
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $36
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $256
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $35 [0]
    connect \B $36 [0]
    connect \Y $37
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $257
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [2]
    connect \B $37 [0]
    connect \Y $38
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $258
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 3
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 3'100
    connect \Y $39
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $259
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $40
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $260
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $39 [0]
    connect \B $40 [0]
    connect \Y $41
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $261
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [3]
    connect \B $41 [0]
    connect \Y $42
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $262
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 3
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 3'101
    connect \Y $43
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $263
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $44
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $264
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $43 [0]
    connect \B $44 [0]
    connect \Y $45
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $265
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [4]
    connect \B $45 [0]
    connect \Y $46
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $266
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 3
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 3'110
    connect \Y $47
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $267
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $48
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $268
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $47 [0]
    connect \B $48 [0]
    connect \Y $49
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $269
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [5]
    connect \B $49 [0]
    connect \Y $50
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $270
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 3
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 3'111
    connect \Y $51
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $271
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $52
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $272
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $51 [0]
    connect \B $52 [0]
    connect \Y $53
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $273
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [6]
    connect \B $53 [0]
    connect \Y $54
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $274
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 4
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 4'1000
    connect \Y $55
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $275
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $56
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $276
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $55 [0]
    connect \B $56 [0]
    connect \Y $57
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $277
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [7]
    connect \B $57 [0]
    connect \Y $58
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $278
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 4
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 4'1001
    connect \Y $59
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $279
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $60
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $280
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $59 [0]
    connect \B $60 [0]
    connect \Y $61
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $281
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [8]
    connect \B $61 [0]
    connect \Y $62
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $282
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 4
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 4'1010
    connect \Y $63
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $283
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $64
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $284
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $63 [0]
    connect \B $64 [0]
    connect \Y $65
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $285
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [9]
    connect \B $65 [0]
    connect \Y $66
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $286
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 4
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 4'1011
    connect \Y $67
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $287
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $68
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $288
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $67 [0]
    connect \B $68 [0]
    connect \Y $69
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $289
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [10]
    connect \B $69 [0]
    connect \Y $70
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $290
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 4
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B 4'1100
    connect \Y $71
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $291
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $72
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $292
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $71 [0]
    connect \B $72 [0]
    connect \Y $73
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $293
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [11]
    connect \B $73 [0]
    connect \Y $74
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $eq $294
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 4
    parameter \B_WIDTH 0
    parameter \Y_WIDTH 1
    connect \A { $19 [0] $15 [0] $11 [0] $6 [0] }
    connect \B {  }
    connect \Y $75
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:29"
  cell $reduce_xor $295
    parameter \A_SIGNED 0
    parameter \A_WIDTH 13
    parameter \Y_WIDTH 1
    connect \A \raw [12:0]
    connect \Y $76
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $and $296
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $75 [0]
    connect \B $76 [0]
    connect \Y $77
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:32"
  cell $xor $297
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \raw [12]
    connect \B $77 [0]
    connect \Y $78
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:33"
  cell $mux $298
    parameter \WIDTH 8
    connect \S \fatal [0]
    connect \A { $74 [0] $70 [0] $66 [0] $62 [0] $54 [0] $50 [0] $46 [0] $38 [0] }
    connect \B 8'00000000
    connect \Y \rd
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:34"
  cell $or $299
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B \corrected [0]
    connect \Y \ram_w_en
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $300
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $79
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $301
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $79 [0]
    connect \B 1'0
    connect \Y $80
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $302
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $80 [0]
    connect \B 1'0
    connect \Y $81
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $303
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $81 [0]
    connect \B 1'0
    connect \Y $82
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $304
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $83
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $305
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $83 [0]
    connect \B 1'0
    connect \Y $84
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $306
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $84 [0]
    connect \B 1'0
    connect \Y $85
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $307
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $85 [0]
    connect \B 1'0
    connect \Y $86
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $308
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $87
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $309
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $87 [0]
    connect \B 1'0
    connect \Y $88
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $310
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $88 [0]
    connect \B 1'0
    connect \Y $89
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $311
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $90
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $312
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $90 [0]
    connect \B 1'0
    connect \Y $91
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $313
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $91 [0]
    connect \B 1'0
    connect \Y $92
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $314
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $93
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $315
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $93 [0]
    connect \B 1'0
    connect \Y $94
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $316
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $94 [0]
    connect \B 1'0
    connect \Y $95
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $317
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $95 [0]
    connect \B 1'0
    connect \Y $96
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $318
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $97
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $319
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $97 [0]
    connect \B 1'0
    connect \Y $98
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $320
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $98 [0]
    connect \B 1'0
    connect \Y $99
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $321
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $99 [0]
    connect \B 1'0
    connect \Y $100
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $322
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $101
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $323
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $101 [0]
    connect \B 1'0
    connect \Y $102
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $324
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $102 [0]
    connect \B 1'0
    connect \Y $103
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $325
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A 1'0
    connect \B 1'0
    connect \Y $104
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $326
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $104 [0]
    connect \B 1'0
    connect \Y $105
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:23"
  cell $xor $327
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $105 [0]
    connect \B 1'0
    connect \Y $106
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:34"
  cell $reduce_xor $328
    parameter \A_SIGNED 0
    parameter \A_WIDTH 12
    parameter \Y_WIDTH 1
    connect \A { 4'0000 $106 [0] 3'000 $103 [0] 1'0 $100 [0] $96 [0] }
    connect \Y $107
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:34"
  cell $mux $329
    parameter \WIDTH 13
    connect \S 1'0
    connect \A { $78 [0] $74 [0] $70 [0] $66 [0] $62 [0] $58 [0] $54 [0] $50 [0] $46 [0] $42 [0] $38 [0] $34 [0] $30 [0] }
    connect \B { $107 [0] 4'0000 $92 [0] 3'000 $89 [0] 1'0 $86 [0] $82 [0] }
    connect \Y \ram_w_data
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $330
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [1]
    connect \Y $108
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $331
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [3:2]
    connect \Y $109
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $332
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $108 [0]
    connect \B $109 [0]
    connect \Y $110
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $333
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [2]
    connect \Y $111
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $334
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [5:4]
    connect \Y $112
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $335
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $111 [0]
    connect \B $112 [0]
    connect \Y $113
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:40"
  cell $or $336
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $110 [0]
    connect \B $113 [0]
    connect \Y $114
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $337
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B \valid [2]
    connect \Y $115
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $338
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B \lanes [5:4]
    connect \Y $116
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $339
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $115 [0]
    connect \B $116 [0]
    connect \Y $117
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:40"
  cell $mux $340
    parameter \WIDTH 2
    connect \S $117 [0]
    connect \A 2'00
    connect \B \lanes [3:2]
    connect \Y $118
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:40"
  cell $mux $341
    parameter \WIDTH 2
    connect \S $114 [0]
    connect \A $118 [1:0]
    connect \B \lanes [1:0]
    connect \Y $119
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:47"
  cell $xor $342
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A $119 [1:0]
    connect \B \voter_fault [1:0]
    connect \Y \vote0
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $343
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B 2'11
    connect \Y $120
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $344
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $120 [0]
    connect \Y $121
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $345
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B 2'11
    connect \Y $122
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $346
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $122 [0]
    connect \Y $123
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $add $347
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A $121 [0]
    connect \B $123 [0]
    connect \Y $124
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $348
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B 2'11
    connect \Y $125
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $349
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $125 [0]
    connect \Y $126
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $add $350
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $124 [1:0]
    connect \B $126 [0]
    connect \Y $127
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:44"
  cell $ge $351
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $127 [2:0]
    connect \B 2'10
    connect \Y $128
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $352
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B 2'10
    connect \Y $129
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $353
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $129 [0]
    connect \Y $130
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $354
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B 2'10
    connect \Y $131
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $355
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $131 [0]
    connect \Y $132
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $add $356
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A $130 [0]
    connect \B $132 [0]
    connect \Y $133
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $357
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B 2'10
    connect \Y $134
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $358
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $134 [0]
    connect \Y $135
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $add $359
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $133 [1:0]
    connect \B $135 [0]
    connect \Y $136
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:44"
  cell $ge $360
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $136 [2:0]
    connect \B 2'10
    connect \Y $137
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $361
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B 1'1
    connect \Y $138
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $362
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B $138 [0]
    connect \Y $139
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $363
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B 1'1
    connect \Y $140
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $364
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B $140 [0]
    connect \Y $141
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $add $365
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 2
    connect \A $139 [0]
    connect \B $141 [0]
    connect \Y $142
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $eq $366
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \lanes [5:4]
    connect \B 1'1
    connect \Y $143
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $and $367
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [2]
    connect \B $143 [0]
    connect \Y $144
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:43"
  cell $add $368
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 3
    connect \A $142 [1:0]
    connect \B $144 [0]
    connect \Y $145
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:44"
  cell $ge $369
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 3
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A $145 [2:0]
    connect \B 2'10
    connect \Y $146
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:44"
  cell $mux $370
    parameter \WIDTH 2
    connect \S $146 [0]
    connect \A 2'00
    connect \B 2'01
    connect \Y $147
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:44"
  cell $mux $371
    parameter \WIDTH 2
    connect \S $137 [0]
    connect \A $147 [1:0]
    connect \B 2'10
    connect \Y $148
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:44"
  cell $mux $372
    parameter \WIDTH 2
    connect \S $128 [0]
    connect \A $148 [1:0]
    connect \B 2'11
    connect \Y $149
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:47"
  cell $xor $373
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A $149 [1:0]
    connect \B \voter_fault [3:2]
    connect \Y \vote1
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $374
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [1]
    connect \Y $150
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $375
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [3:2]
    connect \Y $151
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $376
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $150 [0]
    connect \B $151 [0]
    connect \Y $152
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $377
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B \valid [2]
    connect \Y $153
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $378
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B \lanes [5:4]
    connect \Y $154
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $379
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $153 [0]
    connect \B $154 [0]
    connect \Y $155
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $380
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $152 [0]
    connect \B $155 [0]
    connect \Y $156
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $381
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [2]
    connect \Y $157
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $382
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [5:4]
    connect \Y $158
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $383
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $157 [0]
    connect \B $158 [0]
    connect \Y $159
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $384
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $156 [0]
    connect \B $159 [0]
    connect \Y $160
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:45"
  cell $and $385
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A \lanes [1:0]
    connect \B \lanes [3:2]
    connect \Y $161
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:45"
  cell $and $386
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A \lanes [1:0]
    connect \B \lanes [5:4]
    connect \Y $162
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:45"
  cell $or $387
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A $161 [1:0]
    connect \B $162 [1:0]
    connect \Y $163
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:45"
  cell $and $388
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A \lanes [3:2]
    connect \B \lanes [5:4]
    connect \Y $164
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:45"
  cell $or $389
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A $163 [1:0]
    connect \B $164 [1:0]
    connect \Y $165
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:45"
  cell $mux $390
    parameter \WIDTH 2
    connect \S $160 [0]
    connect \A 2'00
    connect \B $165 [1:0]
    connect \Y $166
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:47"
  cell $xor $391
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 2
    connect \A $166 [1:0]
    connect \B \voter_fault [5:4]
    connect \Y \vote2
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $392
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [1]
    connect \Y $167
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $393
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [3:2]
    connect \Y $168
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $394
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $167 [0]
    connect \B $168 [0]
    connect \Y $169
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $395
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B \valid [2]
    connect \Y $170
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $396
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B \lanes [5:4]
    connect \Y $171
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $397
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $170 [0]
    connect \B $171 [0]
    connect \Y $172
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $398
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $169 [0]
    connect \B $172 [0]
    connect \Y $173
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $399
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [2]
    connect \Y $174
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $400
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [5:4]
    connect \Y $175
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $401
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $174 [0]
    connect \B $175 [0]
    connect \Y $176
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $402
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $173 [0]
    connect \B $176 [0]
    connect \Y \quorum
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $403
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [1]
    connect \Y $177
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $404
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [3:2]
    connect \Y $178
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $405
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $177 [0]
    connect \B $178 [0]
    connect \Y $179
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $406
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B \valid [2]
    connect \Y $180
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $407
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B \lanes [5:4]
    connect \Y $181
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $408
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $180 [0]
    connect \B $181 [0]
    connect \Y $182
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $409
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $179 [0]
    connect \B $182 [0]
    connect \Y $183
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $410
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [2]
    connect \Y $184
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $411
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [5:4]
    connect \Y $185
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $412
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $184 [0]
    connect \B $185 [0]
    connect \Y $186
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $413
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $183 [0]
    connect \B $186 [0]
    connect \Y $187
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $not $414
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $187 [0]
    connect \Y $188
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $ne $415
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote0 [1:0]
    connect \B \vote1 [1:0]
    connect \Y $189
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $or $416
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $188 [0]
    connect \B $189 [0]
    connect \Y $190
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $ne $417
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote1 [1:0]
    connect \B \vote2 [1:0]
    connect \Y $191
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $or $418
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $190 [0]
    connect \B $191 [0]
    connect \Y $192
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $or $419
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $192 [0]
    connect \B \fatal [0]
    connect \Y \alarm
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $420
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [1]
    connect \Y $193
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $421
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [3:2]
    connect \Y $194
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $422
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $193 [0]
    connect \B $194 [0]
    connect \Y $195
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $423
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [1]
    connect \B \valid [2]
    connect \Y $196
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $424
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [3:2]
    connect \B \lanes [5:4]
    connect \Y $197
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $425
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $196 [0]
    connect \B $197 [0]
    connect \Y $198
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $426
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $195 [0]
    connect \B $198 [0]
    connect \Y $199
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $427
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \valid [0]
    connect \B \valid [2]
    connect \Y $200
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $eq $428
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \lanes [1:0]
    connect \B \lanes [5:4]
    connect \Y $201
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:38"
  cell $and $429
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $200 [0]
    connect \B $201 [0]
    connect \Y $202
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:39"
  cell $or $430
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $199 [0]
    connect \B $202 [0]
    connect \Y $203
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $and $431
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \permit [0]
    connect \B $203 [0]
    connect \Y $204
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:49"
  cell $eq $432
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote0 [1:0]
    connect \B \vote1 [1:0]
    connect \Y $205
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:49"
  cell $eq $433
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote1 [1:0]
    connect \B \vote2 [1:0]
    connect \Y $206
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:49"
  cell $or $434
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $205 [0]
    connect \B $206 [0]
    connect \Y $207
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:49"
  cell $eq $435
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote0 [1:0]
    connect \B \vote2 [1:0]
    connect \Y $208
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:49"
  cell $or $436
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $207 [0]
    connect \B $208 [0]
    connect \Y $209
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $and $437
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $204 [0]
    connect \B $209 [0]
    connect \Y $210
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $not $438
    parameter \A_SIGNED 0
    parameter \A_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A \fatal [0]
    connect \Y $211
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $and $439
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $210 [0]
    connect \B $211 [0]
    connect \Y $212
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:50"
  cell $eq $440
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote0 [1:0]
    connect \B \vote1 [1:0]
    connect \Y $213
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:50"
  cell $eq $441
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 2
    parameter \B_WIDTH 2
    parameter \Y_WIDTH 1
    connect \A \vote0 [1:0]
    connect \B \vote2 [1:0]
    connect \Y $214
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:50"
  cell $or $442
    parameter \A_SIGNED 0
    parameter \B_SIGNED 0
    parameter \A_WIDTH 1
    parameter \B_WIDTH 1
    parameter \Y_WIDTH 1
    connect \A $213 [0]
    connect \B $214 [0]
    connect \Y $215
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:50"
  cell $mux $443
    parameter \WIDTH 2
    connect \S $215 [0]
    connect \A \vote1 [1:0]
    connect \B \vote0 [1:0]
    connect \Y $216
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:51"
  cell $mux $444
    parameter \WIDTH 2
    connect \S $212 [0]
    connect \A 2'00
    connect \B $216 [1:0]
    connect \Y \level
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:18"
  cell $meminit_v2 $445
    parameter \MEMID "\\rp"
    parameter \ABITS 0
    parameter \WIDTH 13
    parameter \WORDS 256
    parameter \PRIORITY 0
    connect \ADDR {  }
    connect \DATA 3328'0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
    connect \EN 13'1111111111111
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:20"
  cell $memwr_v2 $446
    parameter \MEMID "\\rp"
    parameter \ABITS 8
    parameter \WIDTH 13
    parameter \CLK_ENABLE 1
    parameter \CLK_POLARITY 1
    parameter \PORTID 0
    parameter \PRIORITY_MASK 0
    connect \ADDR 8'00000000
    connect \DATA \ram_w_data [12:0]
    connect \EN { \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] \ram_w_en [0] }
    connect \CLK \clk [0]
  end

  attribute \src "/workspace/scratch/8c42947b4ae5/J/jtests/core.py:19"
  cell $memrd_v2 $447
    parameter \MEMID "\\rp"
    parameter \ABITS 8
    parameter \WIDTH 13
    parameter \TRANSPARENCY_MASK 1'0
    parameter \COLLISION_X_MASK 1'0
    parameter \ARST_VALUE 13'xxxxxxxxxxxxx
    parameter \SRST_VALUE 13'xxxxxxxxxxxxx
    parameter \INIT_VALUE 13'xxxxxxxxxxxxx
    parameter \CE_OVER_SRST 0
    parameter \CLK_ENABLE 1
    parameter \CLK_POLARITY 1
    connect \ADDR $1 [7:0]
    connect \DATA \ram_r_data
    connect \ARST 1'0
    connect \SRST 1'0
    connect \EN 1'1
    connect \CLK \clk [0]
  end

connect \ram_r_addr $1 [7:0]
connect \addr 8'00000000
connect \ram_w_addr 8'00000000
connect \syn { $19 [0] $15 [0] $11 [0] $6 [0] }
connect \fixed { $78 [0] $74 [0] $70 [0] $66 [0] $62 [0] $58 [0] $54 [0] $50 [0] $46 [0] $42 [0] $38 [0] $34 [0] $30 [0] }
connect \we 1'0
connect \wd 8'00000000

end

