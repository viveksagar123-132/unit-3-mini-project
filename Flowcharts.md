# Flowcharts (v3)

## 1. Student Registration
```mermaid
graph TD
    A([Start]) --> B[/Input Details, Subjects, Marks, Attendance/]
    B --> C{PRN valid & unique?}
    C -- No --> D[/Raise ValueError/]
    C -- Yes --> E{Equal lengths & 0-100 values?}
    E -- No --> D
    E -- Yes --> F[Save Record & Rebuild Sets]
    F --> G([Stop])
    D --> G
```

## 2. Student Search
```mermaid
graph TD
    A([Start]) --> B[/Input PRN/]
    B --> C{PRN exists?}
    C -- No --> D[/Raise KeyError/]
    C -- Yes --> E[Calculate Averages & Grade]
    E --> F[/Display Record/]
    F --> G([Stop])
    D --> G
```

## 3. Update Record
```mermaid
graph TD
    A([Start]) --> B[/Input PRN, New Marks, New Attendance/]
    B --> C{PRN exists?}
    C -- No --> D[/Raise KeyError/]
    C -- Yes --> E{Valid counts & 0-100 range?}
    E -- No --> F[/Raise ValueError/]
    E -- Yes --> G[Update Marks & Attendance]
    G --> H([Stop])
    D --> H
    F --> H
```

## 4. Delete Record
```mermaid
graph TD
    A([Start]) --> B[/Input PRN/]
    B --> C{PRN exists?}
    C -- No --> D[/Raise KeyError/]
    C -- Yes --> E[Delete Record & Rebuild Sets]
    E --> F([Stop])
    D --> F
```

## 5. Save Data
```mermaid
graph TD
    A([Start]) --> B[Convert Database to JSON]
    B --> C[/Write students_data.json/]
    C --> D([Stop])
```

## 6. Load Data
```mermaid
graph TD
    A([Start]) --> B{students_data.json exists?}
    B -- No --> C[/Raise FileNotFoundError/]
    B -- Yes --> D[Load JSON & Rebuild Sets]
    D --> E([Stop])
    C --> E
```

## 7. Generate Report Card
```mermaid
graph TD
    A([Start]) --> B[/Input PRN/]
    B --> C{PRN exists?}
    C -- No --> D[/Raise KeyError/]
    C -- Yes --> E[Compute Stats & Grade]
    E --> F[/Write report_PRN.txt/]
    F --> G([Stop])
    D --> G
```